from datetime import datetime

from app.domain.models.log_entry import LogEntry
from app.domain.repositories.log_repository import LogRepository


class InMemoryLogRepository(LogRepository):
    def __init__(self) -> None:
        self.items: list[LogEntry] = []

    async def create(self, entry: LogEntry) -> LogEntry:
        self.items.append(entry)
        return entry

    async def list(
        self,
        *,
        limit: int,
        offset: int,
        level: str | None,
        from_timestamp: datetime | None,
        to_timestamp: datetime | None,
    ) -> list[LogEntry]:
        items = self.items
        if level:
            items = [item for item in items if item.level == level]
        if from_timestamp:
            items = [item for item in items if item.timestamp >= from_timestamp]
        if to_timestamp:
            items = [item for item in items if item.timestamp <= to_timestamp]
        return sorted(items, key=lambda item: item.timestamp, reverse=True)[offset:offset + limit]

    async def healthcheck(self) -> bool:
        return True
