from fastapi import APIRouter, Depends
from app.api.dependencies import get_logs_service
from app.core.security import CurrentUser, get_current_user, require_permission
from app.schemas.common import PageResponse
from app.schemas.logs import LogEntry, LogSearchQuery
from app.services.logs_service import LogsService

router = APIRouter()


@router.get("", response_model=PageResponse[LogEntry], summary="Search logs")
async def search_logs(
    filters: LogSearchQuery = Depends(),
    user: CurrentUser = Depends(get_current_user),
    service: LogsService = Depends(get_logs_service),
) -> PageResponse[LogEntry]:
    """Search logs from BigQuery using tenant-safe filters."""
    require_permission(user, "logs:read")
    return await service.search(user, filters)
