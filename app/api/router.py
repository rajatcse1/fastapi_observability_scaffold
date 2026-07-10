from fastapi import APIRouter

from app.api.routes import auth, health, logs, users

api_router = APIRouter()
api_router.include_router(auth.router)
api_router.include_router(users.router)
api_router.include_router(logs.router)
api_router.include_router(health.router)
