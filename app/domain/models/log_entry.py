from dataclasses import dataclass
from datetime import datetime
from uuid import UUID


@dataclass(frozen=True, slots=True)
class LogEntry:
    id: UUID
    timestamp: datetime
    level: str
    message: str
    source: str
    actor_user_id: UUID
    request_id: str
    metadata: dict[str, object]
