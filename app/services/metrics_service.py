from app.core.security import CurrentUser
from app.repositories.bigquery.metrics_repo import MetricsBigQueryRepository
from app.schemas.metrics import MetricPoint, MetricsQuery


class MetricsService:
    """Business service for metric dashboard use cases."""

    def __init__(self, metrics_repo: MetricsBigQueryRepository) -> None:
        self.metrics_repo = metrics_repo

    async def get_series(self, user: CurrentUser, filters: MetricsQuery) -> list[MetricPoint]:
        """Return tenant-scoped metric series."""
        rows = await self.metrics_repo.get_series(user.tenant_id, filters)
        return [MetricPoint.model_validate(row) for row in rows]
