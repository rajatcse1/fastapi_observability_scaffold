from fastapi import APIRouter

from app.api.routes import health, logs, users

api_router = APIRouter()
api_router.include_router(users.router)
api_router.include_router(logs.router)
api_router.include_router(health.router)
