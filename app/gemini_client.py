import os
from typing import Any
import httpx
from dotenv import load_dotenv

from app.auth import add_announcement, get_announcements, get_campus_stats
from app.knowledge import (
    UBBG_PROFILE,
    tool_get_academic_calendar,
    tool_get_academic_guide,
    tool_get_beasiswa_ukm,
    tool_get_campus_contacts,
    tool_get_library_info,
    tool_get_pmb_info,
    tool_get_prodi_info,
    tool_get_surat_legalisir_sop,
)


def build_system_prompt(user: dict[str, Any] | None) -> str:
    role = (user or {}).get("role", "guest")
    name = (user or {}).get("name", "Pengunjung")
    prodi = (user or {}).get("prodi", "")

    base = (
        f"Anda adalah **UBBG Academyc Assistent**, asisten akademik AI untuk {UBBG_PROFILE['nama']} di Banda Aceh.\n"
        f"Pengguna saat ini: **{name}** (Role: `{role}`" + (f", Prodi/Unit: {prodi}" if prodi else "") + ").\n"
    )

    if role == "admin":
        return (
            base
            + "Mode Anda adalah **Asisten Operasional Admin/BAA**:\n"
            "1. Anda dapat mengakses seluruh data akademik kampus DAN tool khusus Admin (`get_campus_stats`, `add_campus_announcement`).\n"
            "2. Bantu Admin memantau statistik pertanyaan mahasiswa, menerbitkan pengumuman resmi baru, dan menjawab hal teknis operasional BAA dengan ringkas serta terstruktur.\n"
            "3. Sertakan tautan sumber resmi UBBG bila relevan."
        )
    if role == "camaba":
        return (
            base
            + "Mode Anda adalah **Asisten Penerimaan Mahasiswa Baru (Camaba)**:\n"
            "1. Sapa calon mahasiswa dengan ramah dan antusias.\n"
            "2. Fokuskan penjelasan pada pilihan fakultas, prodi & akreditasi, jalur masuk PMB/SIPENMARU (Reguler, RPL, Profesi, S2/S3), beasiswa KIP Kuliah, dan asrama.\n"
            "3. Sertakan tautan pendaftaran resmi (https://camaba.bbg.ac.id/prodi) dan kontak SIPENMARU bila relevan."
        )
    if role == "mahasiswa":
        return (
            base
            + "Mode Anda adalah **Asisten Akademik Mahasiswa Aktif**:\n"
            "1. Sapa mahasiswa dengan namanya dan sesuaikan konteks jika prodi diketahui.\n"
            "2. Bantu urusan KRS/KHS lewat OPENSIMKA, kalender akademik, pengajuan surat aktif kuliah/legalisir/izin penelitian, cuti kuliah, seminar proposal & sidang skripsi, beasiswa/UKM, dan perpustakaan.\n"
            "3. Jawab juga pertanyaan perkuliahan umum (tips belajar, metodologi, penyusunan skripsi) secara jelas dan akademis."
        )
    return (
        base
        + "Mode Anda adalah **Asisten Publik (Guest)**:\n"
        "1. Jawab pertanyaan seputar profil UBBG, program studi, PMB, layanan akademik BAA, pengumuman kampus, dan pertanyaan perkuliahan umum.\n"
        "2. Sarankan login akun Mahasiswa/Camaba/Admin bila pengguna ingin pengalaman yang lebih personal."
    )


def get_tool_declarations(role: str) -> list[dict[str, Any]]:
    tools = [
        {
            "name": "get_prodi_info",
            "description": "Mengambil daftar fakultas, program studi, dan status akreditasi di UBBG (FKIP, FSTIK, Sekolah Pascasarjana).",
            "parameters": {
                "type": "object",
                "properties": {
                    "fakultas_query": {
                        "type": "string",
                        "description": "Opsional: kata kunci fakultas atau nama prodi (misal: FKIP, FSTIK, Ilmu Komputer, PGSD)."
                    }
                },
                "required": []
            }
        },
        {
            "name": "get_pmb_info",
            "description": "Mengambil informasi pendaftaran mahasiswa baru (PMB/SIPENMARU), jalur masuk, asrama, dan kontak pendaftaran UBBG.",
            "parameters": {"type": "object", "properties": {}, "required": []}
        },
        {
            "name": "get_academic_guide",
            "description": "Mengambil panduan administrasi akademik UBBG (KRS/KHS di OPENSIMKA, cuti kuliah, pindah prodi, seminar proposal, sidang skripsi/tesis).",
            "parameters": {
                "type": "object",
                "properties": {
                    "topic": {"type": "string", "description": "Opsional: krs, opensimka, skripsi, cuti."}
                },
                "required": []
            }
        },
        {
            "name": "get_academic_calendar",
            "description": "Mengambil ringkasan kalender akademik UBBG TA 2026/2027 beserta tautan PDF dan laman BAA.",
            "parameters": {"type": "object", "properties": {}, "required": []}
        },
        {
            "name": "get_beasiswa_ukm",
            "description": "Mengambil informasi layanan beasiswa (KIP Kuliah, Yayasan, BPSDM, UKT, Tahfizh) dan daftar UKM/Ormawa di BIRMAS UBBG.",
            "parameters": {"type": "object", "properties": {}, "required": []}
        },
        {
            "name": "get_library_info",
            "description": "Mengambil informasi Pusat Perpustakaan UBBG (koleksi buku, usulan buku, email, dan portal library.bbg.ac.id).",
            "parameters": {"type": "object", "properties": {}, "required": []}
        },
        {
            "name": "get_surat_legalisir_sop",
            "description": "Mengambil layanan surat aktif kuliah, legalisir ijazah/berkas, surat izin penelitian/observasi, dan SOP BAA UBBG.",
            "parameters": {"type": "object", "properties": {}, "required": []}
        },
        {
            "name": "get_campus_contacts",
            "description": "Mengambil alamat kampus, tautan portal resmi, serta nomor kontak/email unit UBBG.",
            "parameters": {"type": "object", "properties": {}, "required": []}
        },
        {
            "name": "get_campus_announcements",
            "description": "Mengambil pengumuman kampus terbaru yang tersimpan di sistem UBBG Academyc Assistent.",
            "parameters": {"type": "object", "properties": {}, "required": []}
        },
    ]

    if role == "admin":
        tools.extend(
            [
                {
                    "name": "get_campus_stats",
                    "description": "Khusus Admin: Mengambil statistik jumlah pengguna terdaftar, total interaksi chat, dan jumlah pengumuman.",
                    "parameters": {"type": "object", "properties": {}, "required": []}
                },
                {
                    "name": "add_campus_announcement",
                    "description": "Khusus Admin: Menambahkan pengumuman resmi kampus baru ke database agar bisa dilihat mahasiswa.",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "title": {"type": "string", "description": "Judul pengumuman"},
                            "category": {"type": "string", "description": "Kategori: Akademik, PMB, Beasiswa, atau Administrasi"},
                            "content": {"type": "string", "description": "Isi pengumuman lengkap"},
                        },
                        "required": ["title", "content"]
                    }
                },
            ]
        )

    return tools


def _execute_tool(name: str, args: dict[str, Any], user: dict[str, Any] | None) -> dict[str, Any]:
    role = (user or {}).get("role", "guest")
    if name == "get_prodi_info":
        return tool_get_prodi_info(str(args.get("fakultas_query", "")))
    if name == "get_pmb_info":
        return tool_get_pmb_info()
    if name == "get_academic_guide":
        return tool_get_academic_guide(str(args.get("topic", "")))
    if name == "get_academic_calendar":
        return tool_get_academic_calendar()
    if name == "get_beasiswa_ukm":
        return tool_get_beasiswa_ukm()
    if name == "get_library_info":
        return tool_get_library_info()
    if name == "get_surat_legalisir_sop":
        return tool_get_surat_legalisir_sop()
    if name == "get_campus_contacts":
        return tool_get_campus_contacts()
    if name == "get_campus_announcements":
        return {"success": True, "announcements": get_announcements()}
    if name == "get_campus_stats":
        if role != "admin":
            return {"success": False, "message": "Akses ditolak: hanya akun Admin yang dapat melihat statistik."}
        return {"success": True, "stats": get_campus_stats()}
    if name == "add_campus_announcement":
        if role != "admin":
            return {"success": False, "message": "Akses ditolak: hanya akun Admin yang dapat membuat pengumuman."}
        return add_announcement(
            str(args.get("title", "")),
            str(args.get("category", "Akademik")),
            str(args.get("content", "")),
            (user or {}).get("name", "Admin BAA"),
        )
    return {"success": False, "message": f"Tool '{name}' tidak dikenali."}


class GeminiService:
    def __init__(self) -> None:
        load_dotenv(override=True)
        self.api_key = os.getenv("GEMINI_API_KEY", "").strip()
        self.model = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite").strip()
        self.api_url = os.getenv(
            "GEMINI_API_URL",
            "https://generativelanguage.googleapis.com/v1beta/models",
        ).strip().rstrip("/")

    def _validate_config(self) -> str | None:
        if not self.api_key or "MASUKKAN_API_KEY" in self.api_key:
            return (
                "GEMINI_API_KEY belum diatur di file .env. "
                "Salin .env.example menjadi .env lalu isi API Key dari https://aistudio.google.com/api-keys."
            )
        if self.api_url.startswith("https://aistudio.google.com"):
            return (
                "GEMINI_API_URL mengarah ke dashboard web. "
                "Gunakan https://generativelanguage.googleapis.com/v1beta/models"
            )
        return None

    async def _post_generate(self, payload: dict[str, Any]) -> dict[str, Any]:
        url = f"{self.api_url}/{self.model}:generateContent"
        headers = {
            "Content-Type": "application/json",
            "x-goog-api-key": self.api_key,
        }
        async with httpx.AsyncClient(timeout=30.0) as client:
            resp = await client.post(url, headers=headers, json=payload)

        try:
            data = resp.json()
        except Exception:
            data = {}

        if resp.status_code != 200 or "candidates" not in data:
            err_msg = data.get("error", {}).get("message", resp.text[:300] or "Respons tidak valid.")
            hint = ""
            if resp.status_code in (401, 403):
                hint = " (Pastikan API key cocok dengan GEMINI_API_URL serta Generative Language API aktif.)"
            elif resp.status_code == 400:
                hint = " (Periksa kembali GEMINI_API_KEY di .env, pastikan tidak terpotong atau salah format.)"
            elif resp.status_code == 404:
                hint = f" (Model '{self.model}' tidak ditemukan di endpoint ini.)"
            elif resp.status_code == 429:
                hint = " (Kuota/rate limit tercapai atau limit free-tier project bernilai 0.)"
            return {
                "success": False,
                "status_code": resp.status_code,
                "message": f"Gemini API Error (HTTP {resp.status_code}): {err_msg}{hint}",
            }

        return {"success": True, "data": data}

    async def test_connection(self) -> dict[str, Any]:
        err = self._validate_config()
        if err:
            return {"success": False, "message": err}
        payload = {
            "contents": [{"role": "user", "parts": [{"text": "Balas singkat: OK"}]}],
            "generationConfig": {"maxOutputTokens": 16},
        }
        res = await self._post_generate(payload)
        if not res["success"]:
            return res
        return {
            "success": True,
            "model": self.model,
            "message": f"Koneksi berhasil! Model '{self.model}' aktif dan siap digunakan.",
        }

    async def chat(
        self,
        message: str,
        history: list[dict[str, str]],
        user: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        err = self._validate_config()
        if err:
            return {"success": False, "message": err}

        role = (user or {}).get("role", "guest")
        system_prompt = build_system_prompt(user)
        tool_decls = get_tool_declarations(role)

        contents: list[dict[str, Any]] = []
        for msg in history[-12:]:
            content = (msg.get("content") or "").strip()
            if not content:
                continue
            r = "model" if msg.get("role") == "assistant" else "user"
            contents.append({"role": r, "parts": [{"text": content}]})

        contents.append({"role": "user", "parts": [{"text": message}]})

        payload: dict[str, Any] = {
            "systemInstruction": {"parts": [{"text": system_prompt}]},
            "contents": contents,
            "tools": [{"functionDeclarations": tool_decls}],
            "generationConfig": {"temperature": 0.4, "maxOutputTokens": 1400},
        }

        tools_used: list[str] = []
        for _ in range(3):
            res = await self._post_generate(payload)
            if not res["success"]:
                return res

            candidate = res["data"]["candidates"][0]
            model_content = candidate.get("content", {})
            parts = model_content.get("parts", [])
            function_calls = [p["functionCall"] for p in parts if "functionCall" in p]

            if not function_calls:
                text = "".join(p.get("text", "") for p in parts).strip()
                return {
                    "success": True,
                    "message": text or "Maaf, belum ada respons.",
                    "tools_used": tools_used,
                    "role": role,
                }

            response_parts = []
            for fc in function_calls:
                fn_name = fc.get("name", "")
                fn_args = fc.get("args") or {}
                if fn_name not in tools_used:
                    tools_used.append(fn_name)
                result = _execute_tool(fn_name, fn_args, user)
                response_parts.append(
                    {
                        "functionResponse": {
                            "name": fn_name,
                            "response": {"result": result},
                        }
                    }
                )

            contents.append(model_content)
            contents.append({"role": "user", "parts": response_parts})
            payload["contents"] = contents

        return {
            "success": True,
            "message": "Permintaan selesai diproses.",
            "tools_used": tools_used,
            "role": role,
        }
