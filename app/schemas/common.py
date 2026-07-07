from datetime import datetime
from pydantic import BaseModel, Field


class TimeRangeQuery(BaseModel):
    """Common time range and pagination query contract."""

    from_ts: datetime | None = Field(default=None, description="Start timestamp inclusive")
    to_ts: datetime | None = Field(default=None, description="End timestamp exclusive")
    limit: int = Field(default=50, ge=1, le=500)
    cursor: str | None = Field(default=None, description="Opaque pagination cursor")


class PageInfo(BaseModel):
    """Pagination metadata."""

    next_cursor: str | None = None


class PageResponse[T](BaseModel):
    """Generic paginated response."""

    items: list[T]
    page: PageInfo
