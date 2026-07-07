from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db_session
from app.repositories.bigquery.logs_repo import LogsBigQueryRepository
from app.repositories.bigquery.metrics_repo import MetricsBigQueryRepository
from app.repositories.sql.audit_repo import AuditRepository
from app.services.logs_service import LogsService
from app.services.metrics_service import MetricsService


def get_logs_service(session: AsyncSession = Depends(get_db_session)) -> LogsService:
    """Build LogsService with repositories."""
    return LogsService(LogsBigQueryRepository(), AuditRepository(session))


def get_metrics_service() -> MetricsService:
    """Build MetricsService with repositories."""
    return MetricsService(MetricsBigQueryRepository())
