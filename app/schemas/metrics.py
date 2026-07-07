from datetime import datetime
from pydantic import BaseModel, Field
from app.schemas.common import TimeRangeQuery


class MetricsQuery(TimeRangeQuery):
    """Metric query filters."""

    service: str | None = Field(default=None, max_length=100)
    metric_name: str = Field(..., max_length=100)
    interval: str = Field(default="5m", pattern="^(1m|5m|15m|1h|1d)$")


class MetricPoint(BaseModel):
    """Single time-series point."""

    timestamp: datetime
    value: float
