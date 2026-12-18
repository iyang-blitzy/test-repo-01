from pathlib import Path

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.components import BY_NAME, CATALOGUE, FAMILY_CHOICES, FAMILY_LABELS, choose

app = FastAPI(title="Quote App", version="0.1.0")

BASE_DIR = Path(__file__).resolve().parent
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))

app.mount("/static", StaticFiles(directory=str(BASE_DIR / "static")), name="static")


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse(request, "index.html")


@app.get("/hi", response_class=HTMLResponse)
async def hi_page(request: Request, family: str | None = None, pick: str | None = None):
    if pick is not None:
        component = BY_NAME.get(pick)
        if component is None:
            raise HTTPException(status_code=404, detail=f"Unknown component: {pick}")
    elif family is not None:
        if family not in FAMILY_CHOICES:
            raise HTTPException(status_code=404, detail=f"Unknown component family: {family}")
        component = choose(family)
    else:
        component = None

    return templates.TemplateResponse(
        request,
        "hi.html",
        # hi.html reads exactly component, catalogue and families; dropping component or catalogue
        # degrades the page silently, while dropping families raises once a component is drawn.
        {"component": component, "catalogue": CATALOGUE, "families": FAMILY_LABELS},
    )


@app.get("/health")
async def health():
    return {"status": "ok"}
