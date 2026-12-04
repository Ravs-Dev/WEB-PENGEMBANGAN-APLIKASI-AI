const chatBox = document.getElementById("chatBox");
const chatForm = document.getElementById("chatForm");
const messageInput = document.getElementById("messageInput");
const sendBtn = document.getElementById("sendBtn");
const testKeyBtn = document.getElementById("testKeyBtn");
const themeToggleBtn = document.getElementById("themeToggleBtn");
const exportChatBtn = document.getElementById("exportChatBtn");
const clearChatBtn = document.getElementById("clearChatBtn");
const statusBanner = document.getElementById("statusBanner");
const apiDot = document.getElementById("apiDot");
const sidebar = document.getElementById("sidebar");
const toggleSidebarBtn = document.getElementById("toggleSidebarBtn");

const userAvatar = document.getElementById("userAvatar");
const userNameLabel = document.getElementById("userNameLabel");
const userRoleLabel = document.getElementById("userRoleLabel");
const modeSubtitle = document.getElementById("modeSubtitle");
const openAuthBtn = document.getElementById("openAuthBtn");
const logoutBtn = document.getElementById("logoutBtn");
const adminTopicSection = document.getElementById("adminTopicSection");
const authModal = document.getElementById("authModal");
const authError = document.getElementById("authError");
const tabLogin = document.getElementById("tabLogin");
const tabRegister = document.getElementById("tabRegister");
const loginForm = document.getElementById("loginForm");
const registerForm = document.getElementById("registerForm");

let history = [];
let currentUser = null;

function hideWelcomeHero() {
  const hero = document.getElementById("welcomeHero");
  if (hero) hero.remove();
}

function updateAuthUI(user) {
  currentUser = user;
  if (user) {
    userAvatar.textContent = (user.name || "U").charAt(0).toUpperCase();
    userNameLabel.textContent = user.name;
    const roleMap = {
      mahasiswa: "Mahasiswa Aktif",
      camaba: "Calon Mahasiswa",
      admin: "Admin BAA",
    };
    const roleText = roleMap[user.role] || user.role;
    userRoleLabel.textContent = user.prodi ? `${roleText} • ${user.prodi}` : roleText;
    modeSubtitle.textContent = `Mode ${roleText} (${user.name}) • AI menyesuaikan peran Anda`;
    openAuthBtn.textContent = "Ganti Akun";
    logoutBtn.classList.remove("hidden");
    adminTopicSection.classList.toggle("hidden", user.role !== "admin");
  } else {
    userAvatar.textContent = "G";
    userNameLabel.textContent = "Pengunjung (Guest)";
    userRoleLabel.textContent = "Mode Umum • Belum Login";
    modeSubtitle.textContent = "Mode Guest • Login untuk pengalaman AI sesuai peran";
    openAuthBtn.textContent = "Masuk / Daftar";
    logoutBtn.classList.add("hidden");
    adminTopicSection.classList.add("hidden");
  }
}

async function fetchMe() {
  try {
    const res = await fetch("/api/auth/me");
    const data = await res.json();
    if (data.success) updateAuthUI(data.user);
  } catch (e) {
    console.error(e);
  }
}

function escapeHtml(str) {
  return str.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
}

function formatMarkdown(text) {
  const lines = escapeHtml(text).split("\n");
  let html = "";
  let inList = false;
  let inTable = false;

  const formatInline = (s) =>
    s
      .replace(/`([^`]+)`/g, "<code>$1</code>")
      .replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>")
      .replace(/\*(.+?)\*/g, "<em>$1</em>")
      .replace(/\[([^\]]+)\]\((https?:\/\/[^\s)]+)\)/g, '<a href="$2" target="_blank" rel="noopener">$1</a>')
      .replace(/(^|[^"'>])(https?:\/\/[^\s<]+)/g, '$1<a href="$2" target="_blank" rel="noopener">$2</a>');

  for (let i = 0; i < lines.length; i++) {
    const line = lines[i].trim();
    if (line.startsWith("|") && line.endsWith("|")) {
      if (inList) { html += "</ul>"; inList = false; }
      if (/^\|[\s\-:|]+\|$/.test(line)) continue;
      const cells = line.slice(1, -1).split("|").map((c) => c.trim());
      if (!inTable) {
        html += "<table><thead><tr>" + cells.map((c) => `<th>${formatInline(c)}</th>`).join("") + "</tr></thead><tbody>";
        inTable = true;
      } else {
        html += "<tr>" + cells.map((c) => `<td>${formatInline(c)}</td>`).join("") + "</tr>";
      }
      continue;
    } else if (inTable) {
      html += "</tbody></table>";
      inTable = false;
    }

    if (/^[-*]\s+/.test(line)) {
      if (!inList) { html += "<ul>"; inList = true; }
      html += `<li>${formatInline(line.replace(/^[-*]\s+/, ""))}</li>`;
    } else {
      if (inList) { html += "</ul>"; inList = false; }
      if (line === "") {
        html += "<br>";
      } else {
        html += `<div>${formatInline(line)}</div>`;
      }
    }
  }
  if (inList) html += "</ul>";
  if (inTable) html += "</tbody></table>";
  return html;
}

function appendMessage(role, text, toolsUsed = []) {
  hideWelcomeHero();
  const wrapper = document.createElement("div");
  wrapper.className = `msg ${role}`;

  const bubble = document.createElement("div");
  bubble.className = "bubble";
  bubble.innerHTML = formatMarkdown(text);
  wrapper.appendChild(bubble);

  if (role === "ai") {
    const meta = document.createElement("div");
    meta.className = "msg-meta";
    if (toolsUsed.length > 0) {
      const span = document.createElement("span");
      span.textContent = `Function kampus: ${toolsUsed.join(", ")}`;
      meta.appendChild(span);
    }
    const copyBtn = document.createElement("button");
    copyBtn.type = "button";
    copyBtn.className = "copy-btn";
    copyBtn.textContent = "Salin";
    copyBtn.addEventListener("click", () => {
      navigator.clipboard.writeText(text);
      copyBtn.textContent = "Tersalin!";
      setTimeout(() => (copyBtn.textContent = "Salin"), 1500);
    });
    meta.appendChild(copyBtn);
    wrapper.appendChild(meta);
  }

  chatBox.appendChild(wrapper);
  chatBox.scrollTop = chatBox.scrollHeight;
}

async function sendMessage(text) {
  const clean = text.trim();
  if (!clean) return;

  sidebar.classList.remove("open");
  appendMessage("user", clean);
  messageInput.value = "";
  messageInput.style.height = "auto";
  sendBtn.disabled = true;

  const loadingEl = document.createElement("div");
  loadingEl.className = "msg ai";
  loadingEl.innerHTML = '<div class="bubble"><div class="typing-dots"><span></span><span></span><span></span></div></div>';
  chatBox.appendChild(loadingEl);
  chatBox.scrollTop = chatBox.scrollHeight;

  try {
    const res = await fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message: clean, history }),
    });
    const data = await res.json();
    loadingEl.remove();

    if (data.success) {
      appendMessage("ai", data.message, data.tools_used || []);
      history.push({ role: "user", content: clean });
      history.push({ role: "assistant", content: data.message });
    } else {
      appendMessage("ai", `Error: ${data.message}`);
    }
  } catch (err) {
    loadingEl.remove();
    appendMessage("ai", `Gagal menghubungi server lokal: ${err.message}`);
  } finally {
    sendBtn.disabled = false;
    messageInput.focus();
  }
}

chatForm.addEventListener("submit", (e) => {
  e.preventDefault();
  sendMessage(messageInput.value);
});

messageInput.addEventListener("keydown", (e) => {
  if (e.key === "Enter" && !e.shiftKey) {
    e.preventDefault();
    sendMessage(messageInput.value);
  }
});

messageInput.addEventListener("input", () => {
  messageInput.style.height = "auto";
  messageInput.style.height = Math.min(messageInput.scrollHeight, 130) + "px";
});

document.querySelectorAll(".topic-btn").forEach((btn) => {
  btn.addEventListener("click", () => sendMessage(btn.dataset.prompt || ""));
});

toggleSidebarBtn.addEventListener("click", () => sidebar.classList.toggle("open"));

themeToggleBtn.addEventListener("click", () => {
  const root = document.documentElement;
  const next = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
  root.setAttribute("data-theme", next);
  localStorage.setItem("ubbg_theme", next);
});
const savedTheme = localStorage.getItem("ubbg_theme");
if (savedTheme) document.documentElement.setAttribute("data-theme", savedTheme);

testKeyBtn.addEventListener("click", async () => {
  statusBanner.className = "status-banner";
  statusBanner.textContent = "Memeriksa koneksi Gemini API Key...";
  try {
    const res = await fetch("/api/test-key");
    const data = await res.json();
    statusBanner.className = `status-banner ${data.success ? "ok" : "err"}`;
    statusBanner.textContent = data.message;
    apiDot.className = `status-pill ${data.success ? "ok" : "err"}`;
    apiDot.innerHTML = `<span class="dot"></span> ${data.success ? `Aktif (${data.model || "Gemini"})` : "Error"}`;
  } catch (err) {
    statusBanner.className = "status-banner err";
    statusBanner.textContent = `Gagal memeriksa API Key: ${err.message}`;
    apiDot.className = "status-pill err";
    apiDot.innerHTML = `<span class="dot"></span> Offline`;
  }
});

exportChatBtn.addEventListener("click", () => {
  if (history.length === 0) {
    alert("Belum ada percakapan untuk diunduh.");
    return;
  }
  const content = history
    .map((m) => `[${m.role === "user" ? (currentUser ? currentUser.name : "Pengunjung") : "UBBG Academyc Assistent"}]\n${m.content}\n`)
    .join("\n---\n\n");
  const blob = new Blob([content], { type: "text/plain;charset=utf-8" });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = "riwayat-chat-ubbg.txt";
  a.click();
  URL.revokeObjectURL(url);
});

clearChatBtn.addEventListener("click", () => {
  history = [];
  chatBox.innerHTML = "";
  appendMessage("ai", "Riwayat chat telah direset. Silakan ajukan pertanyaan baru seputar UBBG!");
});

openAuthBtn.addEventListener("click", () => {
  authError.classList.add("hidden");
  authModal.classList.remove("hidden");
});

tabLogin.addEventListener("click", () => {
  tabLogin.classList.add("active");
  tabRegister.classList.remove("active");
  loginForm.classList.remove("hidden");
  registerForm.classList.add("hidden");
  authError.classList.add("hidden");
});

tabRegister.addEventListener("click", () => {
  tabRegister.classList.add("active");
  tabLogin.classList.remove("active");
  registerForm.classList.remove("hidden");
  loginForm.classList.add("hidden");
  authError.classList.add("hidden");
});

document.querySelectorAll(".demo-fill").forEach((btn) => {
  btn.addEventListener("click", () => {
    document.getElementById("loginEmail").value = btn.dataset.email;
    document.getElementById("loginPass").value = btn.dataset.pass;
  });
});

loginForm.addEventListener("submit", async (e) => {
  e.preventDefault();
  authError.classList.add("hidden");
  const email = document.getElementById("loginEmail").value;
  const password = document.getElementById("loginPass").value;
  try {
    const res = await fetch("/api/auth/login", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ email, password }),
    });
    const data = await res.json();
    if (!data.success) {
      authError.textContent = data.message;
      authError.classList.remove("hidden");
      return;
    }
    updateAuthUI(data.user);
    authModal.classList.add("hidden");
    appendMessage("ai", `Selamat datang, **${data.user.name}**! Mode AI sekarang disesuaikan untuk peran **${data.user.role}**.`);
  } catch (err) {
    authError.textContent = err.message;
    authError.classList.remove("hidden");
  }
});

registerForm.addEventListener("submit", async (e) => {
  e.preventDefault();
  authError.classList.add("hidden");
  const payload = {
    name: document.getElementById("regName").value,
    email: document.getElementById("regEmail").value,
    role: document.getElementById("regRole").value,
    prodi: document.getElementById("regProdi").value,
    password: document.getElementById("regPass").value,
  };
  try {
    const res = await fetch("/api/auth/register", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    const data = await res.json();
    if (!data.success) {
      authError.textContent = data.message;
      authError.classList.remove("hidden");
      return;
    }
    updateAuthUI(data.user);
    authModal.classList.add("hidden");
    appendMessage("ai", `Akun berhasil dibuat! Selamat datang, **${data.user.name}**.`);
  } catch (err) {
    authError.textContent = err.message;
    authError.classList.remove("hidden");
  }
});

logoutBtn.addEventListener("click", async () => {
  await fetch("/api/auth/logout", { method: "POST" });
  updateAuthUI(null);
  appendMessage("ai", "Anda telah keluar akun. Saat ini AI kembali ke mode **Guest**.");
});

const ipModal = document.getElementById("ipModal");
const checklistModal = document.getElementById("checklistModal");
document.getElementById("openIpBtn").addEventListener("click", () => ipModal.classList.remove("hidden"));
document.getElementById("openChecklistBtn").addEventListener("click", () => checklistModal.classList.remove("hidden"));
document.querySelectorAll(".modal-close").forEach((btn) => {
  btn.addEventListener("click", () => document.getElementById(btn.dataset.close).classList.add("hidden"));
});

const courseRows = document.getElementById("courseRows");
const gradeMap = { A: 4.0, "B+": 3.5, B: 3.0, "C+": 2.5, C: 2.0, D: 1.0, E: 0.0 };

function recalcIP() {
  let totalSks = 0;
  let totalBobot = 0;
  courseRows.querySelectorAll(".course-row").forEach((row) => {
    const sks = Number(row.querySelector(".sks-input").value) || 0;
    const grade = row.querySelector(".grade-select").value;
    totalSks += sks;
    totalBobot += sks * (gradeMap[grade] ?? 0);
  });
  document.getElementById("totalSks").textContent = totalSks;
  document.getElementById("ipScore").textContent = totalSks > 0 ? (totalBobot / totalSks).toFixed(2) : "0.00";
}

function addCourseRow(name = "", sks = 3, grade = "A") {
  const row = document.createElement("div");
  row.className = "course-row";
  row.innerHTML = `
    <input type="text" placeholder="Nama Mata Kuliah" value="${name}" />
    <input type="number" class="sks-input" min="1" max="6" value="${sks}" title="SKS" />
    <select class="grade-select">
      ${Object.keys(gradeMap).map((g) => `<option value="${g}" ${g === grade ? "selected" : ""}>${g}</option>`).join("")}
    </select>
    <button type="button" class="btn-ghost remove-course">&times;</button>
  `;
  row.querySelector(".sks-input").addEventListener("input", recalcIP);
  row.querySelector(".grade-select").addEventListener("change", recalcIP);
  row.querySelector(".remove-course").addEventListener("click", () => {
    row.remove();
    recalcIP();
  });
  courseRows.appendChild(row);
  recalcIP();
}

document.getElementById("addCourseBtn").addEventListener("click", () => addCourseRow());
addCourseRow("Mata Kuliah 1", 3, "A");
addCourseRow("Mata Kuliah 2", 3, "B+");

fetchMe();
