from abc import ABC, abstractmethod
from datetime import datetime

from app.domain.models.log_entry import LogEntry


class LogRepository(ABC):
    @abstractmethod
    async def create(self, entry: LogEntry) -> LogEntry: ...

    @abstractmethod
    async def list(
        self,
        *,
        limit: int,
        offset: int,
        level: str | None,
        from_timestamp: datetime | None,
        to_timestamp: datetime | None,
    ) -> list[LogEntry]: ...

    @abstractmethod
    async def healthcheck(self) -> bool: ...
