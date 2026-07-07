from app.core.security import CurrentUser
from app.repositories.bigquery.logs_repo import LogsBigQueryRepository
from app.repositories.sql.audit_repo import AuditRepository
from app.schemas.common import PageInfo, PageResponse
from app.schemas.logs import LogEntry, LogSearchQuery


class LogsService:
    """Business service for log search use cases."""

    def __init__(self, logs_repo: LogsBigQueryRepository, audit_repo: AuditRepository) -> None:
        self.logs_repo = logs_repo
        self.audit_repo = audit_repo

    async def search(self, user: CurrentUser, filters: LogSearchQuery) -> PageResponse[LogEntry]:
        """Search tenant-scoped logs and record an audit event."""
        rows = await self.logs_repo.search_logs(user.tenant_id, filters)
        await self.audit_repo.record(user.tenant_id, user.user_id, "logs.search", "logs")
        return PageResponse(items=[LogEntry.model_validate(row) for row in rows], page=PageInfo())
