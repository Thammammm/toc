from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse, FileResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from app.api.routes import *

import os

app = FastAPI(title="Top Movies Crawler API")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# API Routers
app.include_router(health_router)
app.include_router(movies_router)

# Exception Handlers
@app.exception_handler(NotFoundError)
async def not_found_handler(_: Request, exc: NotFoundError):
    return JSONResponse(status_code=404, content={"detail": str(exc)})

@app.exception_handler(ScraperError)
async def scraper_error_handler(_: Request, exc: ScraperError):
    return JSONResponse(status_code=500, content={"detail": str(exc)})

# Frontend build path
frontend_path = "/Users/macitham/Work/toc/Movie-Web-Crawler-frontend/dist"

# Static files
app.mount("/assets", StaticFiles(directory=os.path.join(frontend_path, "assets")), name="assets")
app.mount("/member", StaticFiles(directory=os.path.join(frontend_path, "member")), name="member")

# Catch-all route สำหรับ React SPA
@app.get("/{full_path:path}")
async def serve_react(full_path: str):
    return FileResponse(os.path.join(frontend_path, "index.html"))
