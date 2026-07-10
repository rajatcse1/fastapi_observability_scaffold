from datetime import datetime
from typing import Any
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    expires_in: int


class UserResponse(BaseModel):
    id: UUID
    username: str
    email: str
    roles: list[str]
    is_active: bool


class LogCreateRequest(BaseModel):
    level: str = Field(pattern=r"^(?i)(debug|info|warning|error|critical)$")
    message: str = Field(min_length=1, max_length=5000)
    source: str = Field(min_length=1, max_length=200)
    metadata: dict[str, Any] = Field(default_factory=dict)


class LogResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    timestamp: datetime
    level: str
    message: str
    source: str
    actor_user_id: UUID
    request_id: str
    metadata: dict[str, Any]


class HealthResponse(BaseModel):
    status: str
    dependencies: dict[str, str]
    backends: dict[str, str]
