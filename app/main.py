from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.router import api_router
from app.core.config import get_settings
from app.db.base import Base
from app.db.session import engine, SessionLocal
from app.services.auth_service import create_default_admin

settings = get_settings()


@asynccontextmanager
async def lifespan(_: FastAPI):
    Base.metadata.create_all(bind=engine)
    with SessionLocal() as db:
        create_default_admin(db)
    yield


app = FastAPI(
    title=settings.app_name,
    version="1.0.0",
    description="API para autenticacion, catalogo de productos, cotizaciones y generacion de PDF.",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
    lifespan=lifespan,
)
app.include_router(api_router, prefix="/api/v1")
