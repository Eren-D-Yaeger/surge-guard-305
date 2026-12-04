from __future__ import annotations
from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
ROOT = Path(__file__).resolve().parent.parent
WEB = ROOT / "web"
app = FastAPI(title="SurgeGuard305")
@app.get("/api/health")
def health(): return {"ok": True, "service": "SurgeGuard305"}
if (WEB / "dist").exists(): app.mount("/dist", StaticFiles(directory=str(WEB / "dist")), name="dist")
@app.get("/styles.css")
def css(): return FileResponse(WEB / "styles.css")
@app.get("/")
def idx(): return FileResponse(WEB / "index.html")
