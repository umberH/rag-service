from contextlib import asynccontextmanager
from fastapi import FastAPI
import structlog

from rag_service.config import settings
from rag_service.logging import configure_logging


@asynccontextmanager
async def lifespan(app: FastAPI):
    configure_logging()
    log = structlog.get_logger()
    log.info("startup", app=settings.app_name, env=settings.environment)
    yield
    log.info("shutdown")


app = FastAPI(title=settings.app_name, lifespan=lifespan)


@app.get("/")
async def root():
    return {"service": settings.app_name, "status": "running"}


@app.get("/health")
async def health():
    return {"status": "healthy"}