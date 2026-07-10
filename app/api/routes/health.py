from fastapi import APIRouter

from app.api.dependencies.authentication import ContainerDependency
from app.api.schemas import HealthResponse

router = APIRouter(prefix="/health", tags=["Health"])


@router.get("/live")
async def live() -> dict[str, str]:
    return {"status": "alive"}


@router.get("/ready", response_model=HealthResponse)
async def ready(container: ContainerDependency) -> HealthResponse:
    users_ok = await container.users.healthcheck()
    logs_ok = await container.logs.healthcheck()
    return HealthResponse(
        status="ready" if users_ok and logs_ok else "degraded",
        dependencies={
            "users": "up" if users_ok else "down",
            "logs": "up" if logs_ok else "down",
        },
        backends={
            "users": container.user_backend,
            "logs": container.log_backend,
        },
    )
