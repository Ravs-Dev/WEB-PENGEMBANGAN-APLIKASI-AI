const chatBox = document.getElementById("chatBox");
const chatForm = document.getElementById("chatForm");
const messageInput = document.getElementById("messageInput");
const sendBtn = document.getElementById("sendBtn");
const resetChatBtn = document.getElementById("resetChatBtn");
const downloadChatBtn = document.getElementById("downloadChatBtn");
const deleteChatBtn = document.getElementById("deleteChatBtn");
const welcomeHero = document.getElementById("welcomeHero");

let history = [];
let transcript = [];
let activeController = null;
let loadingElement = null;

function escapeHtml(value) {
  return String(value).replace(/&/g, "&amp;").replace(/</g, "&lt;")
    .replace(/>/g, "&gt;").replace(/"/g, "&quot;").replace(/'/g, "&#39;");
}
function formatMarkdown(value) {
  const lines = escapeHtml(value).split("\n");
  let html = "";
  let inList = false;
  let inTable = false;
  function inline(text) {
    return text
      .replace(/\x60([^\x60]+)\x60/g, "<code>$1</code>")
      .replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>")
      .replace(/\*(.+?)\*/g, "<em>$1</em>")
      .replace(/\[([^\]]+)\]\((https?:\/\/[^\s)]+)\)/g, '<a href="$2" target="_blank" rel="noopener noreferrer">$1</a>')
      .replace(/(^|[^"'>])(https?:\/\/[^\s<]+)/g, '$1<a href="$2" target="_blank" rel="noopener noreferrer">$2</a>');
  }
  for (const rawLine of lines) {
    const line = rawLine.trim();
    if (line.startsWith("|") && line.endsWith("|")) {
      if (inList) { html += "</ul>"; inList = false; }
      if (/^\|[\s\-:|]+\|$/.test(line)) continue;
      const cells = line.slice(1, -1).split("|").map((cell) => cell.trim());
      if (!inTable) {
        html += "<table><thead><tr>" + cells.map((cell) => "<th>" + inline(cell) + "</th>").join("") + "</tr></thead><tbody>";
        inTable = true;
      } else {
        html += "<tr>" + cells.map((cell) => "<td>" + inline(cell) + "</td>").join("") + "</tr>";
      }
      continue;
    } else if (inTable) { html += "</tbody></table>"; inTable = false; }
    if (/^[-*]\s+/.test(line)) {
      if (!inList) { html += "<ul>"; inList = true; }
      html += "<li>" + inline(line.replace(/^[-*]\s+/, "")) + "</li>";
    } else {
      if (inList) { html += "</ul>"; inList = false; }
      if (line) html += "<p>" + inline(line) + "</p>";
    }
  }
  if (inList) html += "</ul>";
  if (inTable) html += "</tbody></table>";
  return html;
}
function appendMessage(role, text) {
  welcomeHero.classList.add("hidden");
  const wrapper = document.createElement("article");
  wrapper.className = "msg " + role;
  const bubble = document.createElement("div");
  bubble.className = "bubble";
  if (role === "ai") bubble.innerHTML = formatMarkdown(text);
  else bubble.textContent = text;
  wrapper.appendChild(bubble);
  const meta = document.createElement("div");
  meta.className = "msg-meta";
  const label = document.createElement("span");
  label.textContent = role === "user" ? "Kamu" : role === "system" ? "Info" : "UBBG AI";
  meta.appendChild(label);
  if (role === "ai") {
    const copyButton = document.createElement("button");
    copyButton.type = "button";
    copyButton.className = "copy-btn";
    copyButton.textContent = "Salin";
    copyButton.addEventListener("click", async () => {
      try { await navigator.clipboard.writeText(text); copyButton.textContent = "Tersalin"; }
      catch (error) { copyButton.textContent = "Gagal menyalin"; }
    });
    meta.appendChild(copyButton);
  }
  wrapper.appendChild(meta);
  chatBox.appendChild(wrapper);
  chatBox.scrollTop = chatBox.scrollHeight;
  transcript.push({ role: role, text: text });
}
function stopPendingRequest() {
  if (activeController) { activeController.abort(); activeController = null; }
  if (loadingElement) { loadingElement.remove(); loadingElement = null; }
  sendBtn.disabled = false;
}
async function sendMessage(value) {
  const cleanMessage = value.trim();
  if (!cleanMessage || sendBtn.disabled) return;
  appendMessage("user", cleanMessage);
  messageInput.value = "";
  messageInput.style.height = "auto";
  sendBtn.disabled = true;
  const controller = new AbortController();
  activeController = controller;
  loadingElement = document.createElement("article");
  loadingElement.className = "msg ai";
  loadingElement.innerHTML = '<div class="bubble"><span class="typing-dots"><i></i><i></i><i></i></span></div>';
  chatBox.appendChild(loadingElement);
  chatBox.scrollTop = chatBox.scrollHeight;
  try {
    const response = await fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message: cleanMessage, history: history }),
      signal: controller.signal
    });
    const data = await response.json();
    if (!response.ok || !data.success) throw new Error(data.message || "Terjadi kesalahan saat menghubungi AI.");
    if (loadingElement) { loadingElement.remove(); loadingElement = null; }
    appendMessage("ai", data.message || "Maaf, belum ada respons.");
    history.push({ role: "user", content: cleanMessage });
    history.push({ role: "assistant", content: data.message || "Maaf, belum ada respons." });
  } catch (error) {
    if (error.name !== "AbortError") {
      if (loadingElement) { loadingElement.remove(); loadingElement = null; }
      appendMessage("ai", "Maaf, pesan belum dapat diproses. " + error.message);
    }
  } finally {
    if (activeController === controller) {
      activeController = null;
      loadingElement = null;
      sendBtn.disabled = false;
      messageInput.focus();
    }
  }
}
chatForm.addEventListener("submit", (event) => { event.preventDefault(); sendMessage(messageInput.value); });
messageInput.addEventListener("keydown", (event) => {
  if (event.key === "Enter" && !event.shiftKey) { event.preventDefault(); sendMessage(messageInput.value); }
});
messageInput.addEventListener("input", () => {
  messageInput.style.height = "auto";
  messageInput.style.height = Math.min(messageInput.scrollHeight, 150) + "px";
});
resetChatBtn.addEventListener("click", () => {
  stopPendingRequest();
  history = [];
  appendMessage("system", "Konteks AI sudah direset. Pesan berikutnya dimulai sebagai topik baru. Pesan lama tetap ditampilkan.");
  messageInput.focus();
});
downloadChatBtn.addEventListener("click", () => {
  if (transcript.length === 0) { alert("Belum ada percakapan untuk diunduh."); return; }
  const content = transcript.map((item) => {
    const speaker = item.role === "user" ? "Kamu" : item.role === "system" ? "Info Sistem" : "UBBG AI";
    return speaker + "\n" + item.text;
  }).join("\n\n----------------------------------------\n\n");
  const file = new Blob([content], { type: "text/plain;charset=utf-8" });
  const url = URL.createObjectURL(file);
  const link = document.createElement("a");
  link.href = url;
  link.download = "percakapan-ubbg-ai.txt";
  document.body.appendChild(link);
  link.click();
  link.remove();
  window.setTimeout(() => URL.revokeObjectURL(url), 1000);
});
deleteChatBtn.addEventListener("click", () => {
  if (transcript.length === 0) { alert("Belum ada percakapan yang bisa dihapus."); return; }
  if (!window.confirm("Hapus seluruh percakapan yang tampil saat ini?")) return;
  stopPendingRequest();
  history = [];
  transcript = [];
  chatBox.querySelectorAll(".msg").forEach((message) => message.remove());
  welcomeHero.classList.remove("hidden");
  messageInput.value = "";
  messageInput.focus();
});
messageInput.focus();
