import asyncio
from collections.abc import Sequence
from google.cloud import bigquery
from app.integrations.bigquery_client import get_bigquery_client


class BigQueryRepository:
    """Base repository with safe BigQuery execution helpers."""

    def __init__(self, dataset: str) -> None:
        self.client = get_bigquery_client()
        self.dataset = dataset

    async def query(self, sql: str, params: Sequence[bigquery.ScalarQueryParameter]) -> list[dict]:
        """Execute a parameterized BigQuery query in a worker thread."""
        job_config = bigquery.QueryJobConfig(query_parameters=list(params), use_query_cache=True)

        def run_query() -> list[dict]:
            job = self.client.query(sql, job_config=job_config)
            return [dict(row.items()) for row in job.result()]

        return await asyncio.to_thread(run_query)
