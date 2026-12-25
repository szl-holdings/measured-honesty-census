"""Read-only census boundary; no provider data is admitted without a reviewed pin."""
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI()
STATIC = Path(__file__).resolve().parent / "static"


@app.get("/healthz")
def healthz():
    return {"ok": True, "scope": "PROCESS_LIVENESS", "receipt_state": "UNKNOWN"}


@app.get("/api/census")
def census():
    return {
        "state": "UNKNOWN",
        "reason": "UNBOUND_IMMUTABLE_REVISION_AND_REVIEWED_SCHEMA",
        "dataset_revision": None,
        "observations": [],
        "provider_read_attempted": False,
        "ranking_available": False,
    }


@app.get("/", response_class=HTMLResponse)
def page():
    return (STATIC / "index.html").read_text(encoding="utf-8")


app.mount("/", StaticFiles(directory=STATIC, html=True), name="static")
