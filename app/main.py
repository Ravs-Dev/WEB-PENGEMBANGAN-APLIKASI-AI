from pathlib import Path
from fastapi import Cookie, FastAPI
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from app.auth import (
    get_announcements,
    init_db,
    log_chat,
    login_user,
    register_user,
    verify_session_token,
)
from app.gemini_client import GeminiService
from app.knowledge import UBBG_PROFILE

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"
SESSION_COOKIE = "ubbg_session"

init_db()

app = FastAPI(title="UBBG Academyc Assistent", version="3.0.0")
app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")


class ChatMessage(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    message: str
    history: list[ChatMessage] = []


class LoginRequest(BaseModel):
    email: str
    password: str


class RegisterRequest(BaseModel):
    name: str
    email: str
    password: str
    role: str = "mahasiswa"
    prodi: str = ""


@app.get("/")
async def index():
    return FileResponse(str(STATIC_DIR / "index.html"))


@app.get("/api/auth/me")
async def auth_me(ubbg_session: str | None = Cookie(default=None)):
    user = verify_session_token(ubbg_session)
    return JSONResponse(content={"success": True, "user": user})


@app.post("/api/auth/login")
async def auth_login(req: LoginRequest):
    res = login_user(req.email, req.password)
    if not res["success"]:
        return JSONResponse(content=res, status_code=401)
    resp = JSONResponse(content={"success": True, "user": res["user"]})
    resp.set_cookie(
        key=SESSION_COOKIE,
        value=res["token"],
        httponly=True,
        samesite="lax",
        max_age=60 * 60 * 24 * 7,
    )
    return resp


@app.post("/api/auth/register")
async def auth_register(req: RegisterRequest):
    res = register_user(req.name, req.email, req.password, req.role, req.prodi)
    if not res["success"]:
        return JSONResponse(content=res, status_code=400)
    resp = JSONResponse(content={"success": True, "user": res["user"]})
    resp.set_cookie(
        key=SESSION_COOKIE,
        value=res["token"],
        httponly=True,
        samesite="lax",
        max_age=60 * 60 * 24 * 7,
    )
    return resp


@app.post("/api/auth/logout")
async def auth_logout():
    resp = JSONResponse(content={"success": True, "message": "Berhasil logout."})
    resp.delete_cookie(SESSION_COOKIE)
    return resp


@app.get("/api/announcements")
async def announcements():
    return JSONResponse(content={"success": True, "announcements": get_announcements()})


@app.get("/api/campus-links")
async def campus_links():
    return JSONResponse(content={"success": True, "profile": UBBG_PROFILE})


@app.get("/api/test-key")
async def test_key():
    service = GeminiService()
    result = await service.test_connection()
    status_code = 200 if result["success"] else 400
    return JSONResponse(content=result, status_code=status_code)


@app.post("/api/chat")
async def chat(req: ChatRequest, ubbg_session: str | None = Cookie(default=None)):
    msg = req.message.strip()
    if not msg:
        return JSONResponse(
            content={"success": False, "message": "Pesan tidak boleh kosong."},
            status_code=400,
        )
    user = verify_session_token(ubbg_session)
    service = GeminiService()
    history = [{"role": m.role, "content": m.content} for m in req.history]
    result = await service.chat(msg, history, user)
    if result.get("success"):
        log_chat(user, msg, result.get("tools_used", []))
    status_code = 200 if result["success"] else 500
    return JSONResponse(content=result, status_code=status_code)
