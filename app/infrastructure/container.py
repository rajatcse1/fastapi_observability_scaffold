import asyncio
from dataclasses import dataclass

import structlog
from google.cloud import bigquery
from sqlalchemy.ext.asyncio import AsyncEngine

from app.core.config import Settings
from app.core.security import JwtService
from app.domain.repositories.log_repository import LogRepository
from app.domain.repositories.user_repository import UserRepository
from app.infrastructure.database.repositories.bigquery_log_repository import BigQueryLogRepository
from app.infrastructure.database.repositories.in_memory_log_repository import InMemoryLogRepository
from app.infrastructure.database.repositories.in_memory_user_repository import InMemoryUserRepository
from app.infrastructure.database.repositories.postgres_user_repository import PostgresUserRepository
from app.infrastructure.database.session import create_postgres_resources

logger = structlog.get_logger()


@dataclass(slots=True)
class Container:
    settings: Settings
    users: UserRepository
    logs: LogRepository
    jwt: JwtService
    user_backend: str
    log_backend: str
    postgres_engine: AsyncEngine | None = None

    async def close(self) -> None:
        if self.postgres_engine:
            await self.postgres_engine.dispose()


async def build_container(settings: Settings) -> Container:
    users: UserRepository = InMemoryUserRepository()
    logs: LogRepository = InMemoryLogRepository()
    user_backend = "memory"
    log_backend = "memory"
    postgres_engine: AsyncEngine | None = None

    if settings.postgres_enabled:
        engine, sessions = create_postgres_resources(settings.postgres_dsn)
        candidate = PostgresUserRepository(sessions)
        if await candidate.healthcheck():
            users = candidate
            user_backend = "postgres"
            postgres_engine = engine
        elif settings.dependency_startup_policy == "fail_closed":
            await engine.dispose()
            raise RuntimeError("PostgreSQL is unavailable")
        else:
            await engine.dispose()
            logger.warning("postgres_unavailable_using_memory_fallback")

    if settings.bigquery_enabled:
        if not settings.gcp_project_id:
            raise RuntimeError("GCP_PROJECT_ID is required")
        client = bigquery.Client(project=settings.gcp_project_id)
        table_id = (
            f"{settings.gcp_project_id}.{settings.bigquery_dataset}."
            f"{settings.bigquery_log_table}"
        )
        candidate = BigQueryLogRepository(client, table_id)
        if await candidate.healthcheck():
            logs = candidate
            log_backend = "bigquery"
        elif settings.dependency_startup_policy == "fail_closed":
            raise RuntimeError("BigQuery is unavailable")
        else:
            logger.warning("bigquery_unavailable_using_memory_fallback")

    jwt_service = JwtService(
        secret=settings.jwt_secret,
        algorithm=settings.jwt_algorithm,
        issuer=settings.jwt_issuer,
        audience=settings.jwt_audience,
        access_token_minutes=settings.jwt_access_token_minutes,
    )
    return Container(
        settings=settings,
        users=users,
        logs=logs,
        jwt=jwt_service,
        user_backend=user_backend,
        log_backend=log_backend,
        postgres_engine=postgres_engine,
    )
