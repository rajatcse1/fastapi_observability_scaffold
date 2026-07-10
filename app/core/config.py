from functools import lru_cache
from typing import Literal

from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_name: str = "production-fastapi-service"
    environment: str = "local"
    debug: bool = False
    api_prefix: str = "/api/v1"

    jwt_secret: str = "local-secret-that-is-at-least-32-characters"
    jwt_algorithm: str = "HS256"
    jwt_issuer: str = "production-fastapi-service"
    jwt_audience: str = "production-fastapi-clients"
    jwt_access_token_minutes: int = 30

    postgres_enabled: bool = False
    postgres_dsn: str = "postgresql+asyncpg://app:app@localhost:5432/app"

    bigquery_enabled: bool = False
    gcp_project_id: str | None = None
    bigquery_dataset: str = "observability"
    bigquery_log_table: str = "application_logs"

    dependency_startup_policy: Literal["fail_open", "fail_closed"] = "fail_open"
    log_level: str = "INFO"
    cors_origins: list[str] = ["http://localhost:3000"]

    gateway_user_header: str = "x-authenticated-user"
    gateway_user_id_header: str = "x-authenticated-user-id"
    gateway_user_roles_header: str = "x-authenticated-user-roles"

    otel_enabled: bool = False
    otel_service_name: str = "production-fastapi-service"
    otel_exporter_otlp_endpoint: str = "http://localhost:4317"

    @field_validator("jwt_secret")
    @classmethod
    def validate_secret(cls, value: str) -> str:
        if len(value) < 32:
            raise ValueError("JWT_SECRET must contain at least 32 characters")
        return value


@lru_cache
def get_settings() -> Settings:
    return Settings()
