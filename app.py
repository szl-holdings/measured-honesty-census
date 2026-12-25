"""Read-only census boundary; no provider data is admitted without a reviewed pin."""
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import HTMLResponse, Response
from fastapi.staticfiles import StaticFiles

app = FastAPI()
ROOT = Path(__file__).resolve().parent
STATIC = ROOT / "static"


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


def _local_asset(name, media_type):
    # Docker stages tracked root assets in static/. A local source checkout
    # uses the same tracked root files without duplicating their bytes.
    path = STATIC / name
    if not path.is_file():
        path = ROOT / name
    return Response(path.read_bytes(), media_type=media_type)


@app.get("/szl-space-hologram.css", include_in_schema=False)
def hologram_css():
    return _local_asset("szl-space-hologram.css", "text/css")


@app.get("/szl-space-hologram.js", include_in_schema=False)
def hologram_js():
    return _local_asset("szl-space-hologram.js", "application/javascript")


app.mount("/", StaticFiles(directory=STATIC, html=True), name="static")
