import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.api.v1.routers import api_router
from app.core.tools.local_retriever import local_retriever
from app.core.privacy import PrivacyLogFilter
from app.db.postgres import conversation_store

logging.getLogger().addFilter(PrivacyLogFilter())


@asynccontextmanager
async def lifespan(app: FastAPI):
    local_retriever._ensure_bm25()
    await conversation_store.init_db()
    yield


app = FastAPI(
    title=settings.PROJECT_NAME,
    version="6.0.0",
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc",
)

# Enable CORS restricted to your Cloudflare Pages project and local Vite dev
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_origin_regex=settings.CORS_Origin_REGEX,
    allow_methods=["GET", "POST", "DELETE", "OPTIONS"],
    allow_headers=["Content-Type", "Accept", "X-API-Key", "X-Admin-Pin", "Authorization"],
)

# Mount API v1
app.include_router(api_router, prefix=settings.API_V1_STR)


@app.get("/")
def root():
    return {
        "service": settings.PROJECT_NAME,
        "version": "v6.0",
        "docs": "/docs",
        "health": f"{settings.API_V1_STR}/health",
    }
