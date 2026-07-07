from datetime import datetime
from pydantic import BaseModel, Field
from app.schemas.common import TimeRangeQuery


class LogSearchQuery(TimeRangeQuery):
    """Filters accepted by the log search endpoint."""

    service: str | None = Field(default=None, max_length=100)
    severity: str | None = Field(default=None, pattern="^(DEBUG|INFO|WARN|ERROR|CRITICAL)$")
    trace_id: str | None = Field(default=None, max_length=128)


class LogEntry(BaseModel):
    """Single log row returned to UI."""

    timestamp: datetime
    tenant_id: str
    service: str
    severity: str
    message: str
    trace_id: str | None = None
    request_id: str | None = None
