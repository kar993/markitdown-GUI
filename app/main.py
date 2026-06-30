from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.requests import Request
from pathlib import Path
import sys
import threading

from app.routes.convert import router

app = FastAPI(title="Markitdown-GUI")
app.include_router(router)

_shutdown_callback = None
_shutdown_timer = None
_active_sessions = 0
_sessions_lock = threading.Lock()


def register_shutdown(callback):
    global _shutdown_callback
    _shutdown_callback = callback


def _do_shutdown():
    if _shutdown_callback:
        _shutdown_callback()


def _schedule_shutdown():
    global _shutdown_timer
    if _shutdown_timer:
        _shutdown_timer.cancel()
    _shutdown_timer = threading.Timer(1.5, _do_shutdown)
    _shutdown_timer.daemon = True
    _shutdown_timer.start()


def _cancel_shutdown():
    global _shutdown_timer
    if _shutdown_timer:
        _shutdown_timer.cancel()
        _shutdown_timer = None


@app.post("/session/open")
async def session_open():
    global _active_sessions
    with _sessions_lock:
        _active_sessions += 1
        _cancel_shutdown()
    return {"ok": True}


@app.post("/session/close")
async def session_close():
    global _active_sessions
    with _sessions_lock:
        _active_sessions -= 1
        if _active_sessions <= 0:
            _active_sessions = 0
            _schedule_shutdown()
    return {"ok": True}

if getattr(sys, "frozen", False):
    BASE_DIR = Path(sys._MEIPASS) / "app"
else:
    BASE_DIR = Path(__file__).parent

templates = Jinja2Templates(directory=BASE_DIR / "templates")

app.mount(
    "/static",
    StaticFiles(directory=BASE_DIR / "static"),
    name="static",
)

@app.get("/")
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
    )