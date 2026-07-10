from datetime import UTC, datetime
from uuid import UUID, uuid4

from app.domain.models.log_entry import LogEntry
from app.domain.repositories.log_repository import LogRepository


class LogService:
    def __init__(self, logs: LogRepository) -> None:
        self.logs = logs

    async def create_log(
        self,
        *,
        level: str,
        message: str,
        source: str,
        actor_user_id: UUID,
        request_id: str,
        metadata: dict[str, object],
    ) -> LogEntry:
        return await self.logs.create(
            LogEntry(
                id=uuid4(),
                timestamp=datetime.now(UTC),
                level=level.upper(),
                message=message,
                source=source,
                actor_user_id=actor_user_id,
                request_id=request_id,
                metadata=metadata,
            )
        )

    async def list_logs(
        self,
        *,
        limit: int,
        offset: int,
        level: str | None,
        from_timestamp: datetime | None,
        to_timestamp: datetime | None,
    ) -> list[LogEntry]:
        return await self.logs.list(
            limit=limit,
            offset=offset,
            level=level.upper() if level else None,
            from_timestamp=from_timestamp,
            to_timestamp=to_timestamp,
        )
