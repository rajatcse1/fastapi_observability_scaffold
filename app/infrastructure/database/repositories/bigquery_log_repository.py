import asyncio
import json
from datetime import datetime
from uuid import UUID

from google.cloud import bigquery

from app.core.exceptions import DependencyUnavailableError
from app.domain.models.log_entry import LogEntry
from app.domain.repositories.log_repository import LogRepository


class BigQueryLogRepository(LogRepository):
    def __init__(self, client: bigquery.Client, table_id: str) -> None:
        self.client = client
        self.table_id = table_id

    async def create(self, entry: LogEntry) -> LogEntry:
        row = {
            "id": str(entry.id),
            "timestamp": entry.timestamp.isoformat(),
            "level": entry.level,
            "message": entry.message,
            "source": entry.source,
            "actor_user_id": str(entry.actor_user_id),
            "request_id": entry.request_id,
            "metadata_json": json.dumps(entry.metadata, default=str),
        }
        errors = await asyncio.to_thread(self.client.insert_rows_json, self.table_id, [row])
        if errors:
            raise DependencyUnavailableError("BigQuery rejected the log record")
        return entry

    async def list(
        self,
        *,
        limit: int,
        offset: int,
        level: str | None,
        from_timestamp: datetime | None,
        to_timestamp: datetime | None,
    ) -> list[LogEntry]:
        clauses: list[str] = []
        params: list[bigquery.ScalarQueryParameter] = []

        if level:
            clauses.append("level = @level")
            params.append(bigquery.ScalarQueryParameter("level", "STRING", level))
        if from_timestamp:
            clauses.append("timestamp >= @from_timestamp")
            params.append(bigquery.ScalarQueryParameter("from_timestamp", "TIMESTAMP", from_timestamp))
        if to_timestamp:
            clauses.append("timestamp <= @to_timestamp")
            params.append(bigquery.ScalarQueryParameter("to_timestamp", "TIMESTAMP", to_timestamp))

        params.extend(
            [
                bigquery.ScalarQueryParameter("limit", "INT64", limit),
                bigquery.ScalarQueryParameter("offset", "INT64", offset),
            ]
        )
        where = f"WHERE {' AND '.join(clauses)}" if clauses else ""
        query = f'''
            SELECT id, timestamp, level, message, source, actor_user_id,
                   request_id, metadata_json
            FROM `{self.table_id}`
            {where}
            ORDER BY timestamp DESC
            LIMIT @limit OFFSET @offset
        '''
        config = bigquery.QueryJobConfig(query_parameters=params)
        rows = await asyncio.to_thread(
            lambda: list(self.client.query(query, job_config=config).result())
        )
        return [
            LogEntry(
                id=UUID(row.id),
                timestamp=row.timestamp,
                level=row.level,
                message=row.message,
                source=row.source,
                actor_user_id=UUID(row.actor_user_id),
                request_id=row.request_id,
                metadata=json.loads(row.metadata_json or "{}"),
            )
            for row in rows
        ]

    async def healthcheck(self) -> bool:
        try:
            await asyncio.to_thread(lambda: list(self.client.query("SELECT 1").result(timeout=5)))
            return True
        except Exception:
            return False
