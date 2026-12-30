from fastapi import APIRouter

from app.api.v1.routes import health_router

api_router = APIRouter()

api_router.include_router(health_router)