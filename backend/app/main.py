from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pathlib import Path

from .database import init_db
from .routers import employees, shifts, coverage, incidents, plan

app = FastAPI(title="Turnos MVP", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---- Mini UI (/ui) ----
UI_DIR = Path(__file__).parent / "ui"   # -> backend/app/ui
app.mount("/ui", StaticFiles(directory=str(UI_DIR), html=True), name="ui")

# ---- API ----
app.include_router(employees.router, prefix="/employees", tags=["employees"])
app.include_router(shifts.router,     prefix="/shifts",    tags=["shifts"])
app.include_router(coverage.router,   prefix="/coverage",  tags=["coverage"])
app.include_router(incidents.router,  prefix="/incidents", tags=["incidents"])
app.include_router(plan.router,       prefix="/plan",      tags=["plan"])

@app.on_event("startup")
def on_startup():
    init_db()

@app.get("/", tags=["health"])
def health():
    return {"status": "ok"}