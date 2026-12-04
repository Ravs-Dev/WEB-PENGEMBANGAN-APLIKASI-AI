"""
Manajemen akun pengguna, autentikasi sesi, dan data pengumuman/log kampus berbasis SQLite.
"""

import hashlib
import hmac
import os
import secrets
import sqlite3
from pathlib import Path
from typing import Any

DB_PATH = Path(__file__).resolve().parent.parent / "storage" / "ubbg_assistant.db"
SECRET_KEY = os.getenv("APP_SECRET_KEY", "ubbg-academyc-assistent-secret-2026")


def _get_conn() -> sqlite3.Connection:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(DB_PATH))
    conn.row_factory = sqlite3.Row
    return conn


def _hash_password(password: str, salt: str | None = None) -> str:
    salt = salt or secrets.token_hex(8)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt.encode("utf-8"), 100_000).hex()
    return f"{salt}${digest}"


def _verify_password(password: str, stored: str) -> bool:
    if "$" not in stored:
        return False
    salt, _ = stored.split("$", 1)
    return hmac.compare_digest(_hash_password(password, salt), stored)


def init_db() -> None:
    conn = _get_conn()
    cur = conn.cursor()
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL,
            role TEXT NOT NULL DEFAULT 'mahasiswa',
            prodi TEXT DEFAULT '',
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS announcements (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            category TEXT NOT NULL DEFAULT 'Akademik',
            content TEXT NOT NULL,
            created_by TEXT DEFAULT 'Admin BAA',
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS chat_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            user_role TEXT NOT NULL,
            question TEXT NOT NULL,
            tools_used TEXT DEFAULT '',
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
        """
    )

    # Seed akun demo jika belum ada
    demos = [
        ("Rina Mahasiswi", "mahasiswa@bbg.ac.id", "mhs123", "mahasiswa", "S1 Ilmu Komputer"),
        ("Budi Calon Mahasiswa", "camaba@bbg.ac.id", "camaba123", "camaba", "Peminat PGSD"),
        ("Admin BAA UBBG", "admin@bbg.ac.id", "admin123", "admin", "Biro Administrasi Akademik"),
    ]
    for name, email, pw, role, prodi in demos:
        exists = cur.execute("SELECT id FROM users WHERE email = ?", (email,)).fetchone()
        if not exists:
            cur.execute(
                "INSERT INTO users (name, email, password_hash, role, prodi) VALUES (?, ?, ?, ?, ?)",
                (name, email, _hash_password(pw), role, prodi),
            )

    # Seed pengumuman awal jika kosong
    ann_count = cur.execute("SELECT COUNT(*) FROM announcements").fetchone()[0]
    if ann_count == 0:
        cur.execute(
            """
            INSERT INTO announcements (title, category, content, created_by) VALUES
            ('Pengisian KRS & Revisi MK di OPENSIMKA', 'Akademik', 'Mahasiswa aktif diimbau melakukan registrasi dan pengisian KRS sesuai jadwal Kalender Akademik TA 2026/2027 di portal opensimka.bbg.ac.id.', 'Admin BAA UBBG'),
            ('Layanan Surat Aktif Kuliah & Legalisir', 'Administrasi', 'Pengajuan surat aktif kuliah dan legalisir berkas di BAA kini tersedia dengan pilihan ambil langsung di kampus maupun pengiriman via kurir.', 'Admin BAA UBBG')
            """
        )

    conn.commit()
    conn.close()


def create_session_token(user_id: int) -> str:
    payload = str(user_id)
    sig = hmac.new(SECRET_KEY.encode("utf-8"), payload.encode("utf-8"), hashlib.sha256).hexdigest()
    return f"{payload}.{sig}"


def verify_session_token(token: str | None) -> dict[str, Any] | None:
    if not token or "." not in token:
        return None
    payload, sig = token.split(".", 1)
    expected = hmac.new(SECRET_KEY.encode("utf-8"), payload.encode("utf-8"), hashlib.sha256).hexdigest()
    if not hmac.compare_digest(sig, expected):
        return None
    try:
        uid = int(payload)
    except ValueError:
        return None
    conn = _get_conn()
    row = conn.execute("SELECT id, name, email, role, prodi FROM users WHERE id = ?", (uid,)).fetchone()
    conn.close()
    return dict(row) if row else None


def login_user(email: str, password: str) -> dict[str, Any]:
    init_db()
    conn = _get_conn()
    row = conn.execute(
        "SELECT id, name, email, password_hash, role, prodi FROM users WHERE email = ?",
        (email.strip().lower(),),
    ).fetchone()
    conn.close()
    if not row or not _verify_password(password, row["password_hash"]):
        return {"success": False, "message": "Email atau password salah."}
    user = {k: row[k] for k in ("id", "name", "email", "role", "prodi")}
    return {"success": True, "user": user, "token": create_session_token(user["id"])}


def register_user(name: str, email: str, password: str, role: str = "mahasiswa", prodi: str = "") -> dict[str, Any]:
    init_db()
    clean_name = name.strip()
    clean_email = email.strip().lower()
    if not clean_name or not clean_email or len(password) < 6:
        return {"success": False, "message": "Nama, email wajib diisi, dan password minimal 6 karakter."}
    if role not in ("mahasiswa", "camaba"):
        role = "mahasiswa"
    conn = _get_conn()
    if conn.execute("SELECT id FROM users WHERE email = ?", (clean_email,)).fetchone():
        conn.close()
        return {"success": False, "message": "Email sudah terdaftar. Silakan login."}
    cur = conn.execute(
        "INSERT INTO users (name, email, password_hash, role, prodi) VALUES (?, ?, ?, ?, ?)",
        (clean_name, clean_email, _hash_password(password), role, prodi.strip()),
    )
    conn.commit()
    uid = cur.lastrowid
    conn.close()
    user = {"id": uid, "name": clean_name, "email": clean_email, "role": role, "prodi": prodi.strip()}
    return {"success": True, "user": user, "token": create_session_token(uid)}


def log_chat(user: dict[str, Any] | None, question: str, tools_used: list[str]) -> None:
    try:
        init_db()
        conn = _get_conn()
        conn.execute(
            "INSERT INTO chat_logs (user_id, user_role, question, tools_used) VALUES (?, ?, ?, ?)",
            (user["id"] if user else None, user["role"] if user else "guest", question[:300], ",".join(tools_used)),
        )
        conn.commit()
        conn.close()
    except Exception:
        pass


def get_announcements() -> list[dict[str, Any]]:
    init_db()
    conn = _get_conn()
    rows = conn.execute(
        "SELECT id, title, category, content, created_by, created_at FROM announcements ORDER BY id DESC LIMIT 10"
    ).fetchall()
    conn.close()
    return [dict(r) for r in rows]


def add_announcement(title: str, category: str, content: str, created_by: str) -> dict[str, Any]:
    init_db()
    conn = _get_conn()
    cur = conn.execute(
        "INSERT INTO announcements (title, category, content, created_by) VALUES (?, ?, ?, ?)",
        (title.strip(), category.strip() or "Akademik", content.strip(), created_by),
    )
    conn.commit()
    aid = cur.lastrowid
    conn.close()
    return {"success": True, "id": aid, "message": f"Pengumuman '{title.strip()}' berhasil ditambahkan."}


def get_campus_stats() -> dict[str, Any]:
    init_db()
    conn = _get_conn()
    total_users = conn.execute("SELECT COUNT(*) FROM users").fetchone()[0]
    total_chats = conn.execute("SELECT COUNT(*) FROM chat_logs").fetchone()[0]
    total_announcements = conn.execute("SELECT COUNT(*) FROM announcements").fetchone()[0]
    by_role = [
        dict(r)
        for r in conn.execute("SELECT user_role, COUNT(*) as total FROM chat_logs GROUP BY user_role").fetchall()
    ]
    conn.close()
    return {
        "total_users": total_users,
        "total_chats": total_chats,
        "total_announcements": total_announcements,
        "chats_by_role": by_role,
    }
