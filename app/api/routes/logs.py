from datetime import datetime
from typing import Annotated

from fastapi import APIRouter, Depends, Query, Request

from app.api.dependencies.authentication import ContainerDependency
from app.api.dependencies.authorization import require_permission
from app.api.schemas import LogCreateRequest, LogResponse
from app.core.security import TokenClaims
from app.domain.models.role import Permission
from app.domain.services.log_service import LogService

router = APIRouter(prefix="/logs", tags=["Logs"])


@router.post("", response_model=LogResponse, status_code=201)
async def create_log(
    payload: LogCreateRequest,
    request: Request,
    claims: Annotated[TokenClaims, Depends(require_permission(Permission.LOG_CREATE))],
    container: ContainerDependency,
) -> LogResponse:
    entry = await LogService(container.logs).create_log(
        level=payload.level,
        message=payload.message,
        source=payload.source,
        actor_user_id=claims.user_id,
        request_id=request.state.request_id,
        metadata=payload.metadata,
    )
    return LogResponse.model_validate(entry)


@router.get("", response_model=list[LogResponse])
async def list_logs(
    claims: Annotated[TokenClaims, Depends(require_permission(Permission.LOG_READ))],
    container: ContainerDependency,
    limit: Annotated[int, Query(ge=1, le=500)] = 100,
    offset: Annotated[int, Query(ge=0)] = 0,
    level: str | None = None,
    from_timestamp: datetime | None = None,
    to_timestamp: datetime | None = None,
) -> list[LogResponse]:
    entries = await LogService(container.logs).list_logs(
        limit=limit,
        offset=offset,
        level=level,
        from_timestamp=from_timestamp,
        to_timestamp=to_timestamp,
    )
    return [LogResponse.model_validate(entry) for entry in entries]
