from google.cloud import bigquery
from app.core.config import get_settings
from app.repositories.bigquery.base import BigQueryRepository
from app.schemas.metrics import MetricsQuery


class MetricsBigQueryRepository(BigQueryRepository):
    """BigQuery repository for metric time-series."""

    def __init__(self) -> None:
        settings = get_settings()
        super().__init__(settings.bigquery_dataset)

    async def get_series(self, tenant_id: str, filters: MetricsQuery) -> list[dict]:
        """Return metric points for one tenant and one metric."""
        sql = f"""
        SELECT bucket_ts AS timestamp, AVG(value) AS value
        FROM `{self.dataset}.metrics`
        WHERE tenant_id = @tenant_id
          AND metric_name = @metric_name
          AND (@service IS NULL OR service = @service)
          AND (@from_ts IS NULL OR bucket_ts >= @from_ts)
          AND (@to_ts IS NULL OR bucket_ts < @to_ts)
        GROUP BY bucket_ts
        ORDER BY bucket_ts ASC
        LIMIT @limit
        """
        params = [
            bigquery.ScalarQueryParameter("tenant_id", "STRING", tenant_id),
            bigquery.ScalarQueryParameter("metric_name", "STRING", filters.metric_name),
            bigquery.ScalarQueryParameter("service", "STRING", filters.service),
            bigquery.ScalarQueryParameter("from_ts", "TIMESTAMP", filters.from_ts),
            bigquery.ScalarQueryParameter("to_ts", "TIMESTAMP", filters.to_ts),
            bigquery.ScalarQueryParameter("limit", "INT64", filters.limit),
        ]
        return await self.query(sql, params)
