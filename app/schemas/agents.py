from datetime import datetime
from pydantic import BaseModel


class AgentRun(BaseModel):
    """AI agent run detail for dashboard."""

    run_id: str
    agent_id: str
    tenant_id: str
    status: str
    model: str
    input_tokens: int
    output_tokens: int
    cost_usd: float
    latency_ms: int
    started_at: datetime
