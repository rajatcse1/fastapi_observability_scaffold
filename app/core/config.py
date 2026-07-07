from functools import lru_cache
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_name: str = "observability-backend"
    environment: str = "local"
    debug: bool = False
    api_v1_prefix: str = "/api/v1"
    database_url: str
    bigquery_project: str
    bigquery_dataset: str
    redis_url: str = "redis://localhost:6379/0"
    tyk_shared_secret: str = Field(default="change-me", repr=False)
    allowed_origins: str = "http://localhost:3000"
    otel_enabled: bool = False

    @property
    def cors_origins(self) -> list[str]:
        """Return parsed CORS origins."""
        return [origin.strip() for origin in self.allowed_origins.split(",") if origin.strip()]


@lru_cache
def get_settings() -> Settings:
    """Return cached settings instance."""
    return Settings()  # type: ignore[call-arg]
