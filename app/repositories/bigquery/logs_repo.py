from google.cloud import bigquery
from app.core.config import get_settings
from app.repositories.bigquery.base import BigQueryRepository
from app.schemas.logs import LogSearchQuery


class LogsBigQueryRepository(BigQueryRepository):
    """BigQuery repository for log search."""

    def __init__(self) -> None:
        settings = get_settings()
        super().__init__(settings.bigquery_dataset)

    async def search_logs(self, tenant_id: str, filters: LogSearchQuery) -> list[dict]:
        """Search logs with enforced tenant isolation and parameterized filters."""
        sql = f"""
        SELECT timestamp, tenant_id, service, severity, message, trace_id, request_id
        FROM `{self.dataset}.logs`
        WHERE tenant_id = @tenant_id
          AND (@service IS NULL OR service = @service)
          AND (@severity IS NULL OR severity = @severity)
          AND (@trace_id IS NULL OR trace_id = @trace_id)
          AND (@from_ts IS NULL OR timestamp >= @from_ts)
          AND (@to_ts IS NULL OR timestamp < @to_ts)
        ORDER BY timestamp DESC
        LIMIT @limit
        """
        params = [
            bigquery.ScalarQueryParameter("tenant_id", "STRING", tenant_id),
            bigquery.ScalarQueryParameter("service", "STRING", filters.service),
            bigquery.ScalarQueryParameter("severity", "STRING", filters.severity),
            bigquery.ScalarQueryParameter("trace_id", "STRING", filters.trace_id),
            bigquery.ScalarQueryParameter("from_ts", "TIMESTAMP", filters.from_ts),
            bigquery.ScalarQueryParameter("to_ts", "TIMESTAMP", filters.to_ts),
            bigquery.ScalarQueryParameter("limit", "INT64", filters.limit),
        ]
        return await self.query(sql, params)
