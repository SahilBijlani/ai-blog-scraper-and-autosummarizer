import os
from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from dotenv import load_dotenv

from app.store import init_db, get_all, get_by_id

load_dotenv()

BASE_URL = os.getenv("BASE_URL", "").rstrip("/")

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")


@app.on_event("startup")
def startup():
    init_db()

    if os.getenv("RUN_PIPELINE_ON_STARTUP") == "true":
        from app.pipeline import run_pipeline
        run_pipeline("https://blog.cloudflare.com")


@app.get("/", response_class=HTMLResponse)
def index(request: Request):
    items = get_all()
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "items": items,
            "base_url": BASE_URL
        }
    )


@app.get("/summaries/{sid}", response_class=HTMLResponse)
def summary(request: Request, sid: str):
    data = get_by_id(sid)
    if not data:
        raise HTTPException(status_code=404, detail="Summary not found")

    return templates.TemplateResponse(
        "summary.html",
        {
            "request": request,
            "data": data,
            "base_url": BASE_URL
        }
    )
