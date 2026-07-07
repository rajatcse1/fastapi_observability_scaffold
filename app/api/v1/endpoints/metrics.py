from fastapi import APIRouter, Depends
from app.api.dependencies import get_metrics_service
from app.core.security import CurrentUser, get_current_user, require_permission
from app.schemas.metrics import MetricPoint, MetricsQuery
from app.services.metrics_service import MetricsService

router = APIRouter()


@router.get("/series", response_model=list[MetricPoint], summary="Get metric time-series")
async def get_metric_series(
    filters: MetricsQuery = Depends(),
    user: CurrentUser = Depends(get_current_user),
    service: MetricsService = Depends(get_metrics_service),
) -> list[MetricPoint]:
    """Return aggregated metric time-series from BigQuery."""
    require_permission(user, "metrics:read")
    return await service.get_series(user, filters)
