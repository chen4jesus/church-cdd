from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import get_settings
from app.core.database import init_db
from app.routes import main as main_routes
from app.data_loader import get_church_info, get_history, get_fellowships, get_ministries, get_sermons
from app import schemas
from scripts.export_schemas import export_schemas

import os

settings = get_settings()

app = FastAPI(title=settings.PROJECT_NAME, openapi_url=f"{settings.API_V1_STR}/openapi.json")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# API Routes
app.include_router(main_routes.router, prefix=settings.API_V1_STR)

# Static Files
# Serve 'public' directory as /static
public_dir = os.path.join(os.path.dirname(__file__), '..', 'public')
if not os.path.exists(public_dir):
    os.makedirs(public_dir)

app.mount("/static", StaticFiles(directory=public_dir), name="static")

# Templates
templates_dir = os.path.join(os.path.dirname(__file__), 'templates')
templates = Jinja2Templates(directory=templates_dir)

# Page Routes
@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    church_info = get_church_info()
    return templates.TemplateResponse("index.html", {
        "request": request,
        "title": "首页",
        "church": church_info
    })

@app.get("/about", response_class=HTMLResponse)
async def about(request: Request):
    church_info = get_church_info()
    return templates.TemplateResponse("about.html", {
        "request": request,
        "title": "关于我们",
        "church": church_info
    })

@app.get("/history", response_class=HTMLResponse)
async def history(request: Request):
    history_data = get_history()
    return templates.TemplateResponse("history.html", {
        "request": request,
        "title": "教会历史",
        "history": history_data
    })

@app.get("/fellowships", response_class=HTMLResponse)
async def fellowships(request: Request):
    fellowships_data = get_fellowships()
    return templates.TemplateResponse("fellowships.html", {
        "request": request,
        "title": "团契小组",
        "fellowships": fellowships_data
    })

@app.get("/ministries", response_class=HTMLResponse)
async def ministries(request: Request):
    ministries_data = get_ministries()
    return templates.TemplateResponse("ministries.html", {
        "request": request,
        "title": "事工与活动",
        "ministries": ministries_data
    })

@app.get("/sermons", response_class=HTMLResponse)
async def sermons(request: Request):
    sermons_data = get_sermons()
    return templates.TemplateResponse("sermons.html", {
        "request": request,
        "title": "主日讲道",
        "sermons": sermons_data
    })

@app.get("/contact", response_class=HTMLResponse)
async def contact(request: Request):
    church_info = get_church_info()
    return templates.TemplateResponse("contact.html", {
        "request": request,
        "title": "联系我们",
        "church": church_info
    })

@app.get("/api/schemas")
async def get_all_schemas():
    return {
        "church_info": schemas.ChurchInfo.model_json_schema(),
        "fellowships": schemas.Fellowships.model_json_schema(),
        "history": schemas.History.model_json_schema(),
        "ministries": schemas.Ministries.model_json_schema(),
        "sermons": schemas.Sermons.model_json_schema()
    }

@app.on_event("startup")
def on_startup():
    init_db()
    try:
        export_schemas()
    except Exception as e:
        print(f"Failed to export schemas: {e}")
