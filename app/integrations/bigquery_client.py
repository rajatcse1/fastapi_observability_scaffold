from functools import lru_cache
from google.cloud import bigquery
from app.core.config import get_settings


@lru_cache
def get_bigquery_client() -> bigquery.Client:
    """Return cached BigQuery client.

    Authentication is handled by Google Application Default Credentials.
    """
    settings = get_settings()
    return bigquery.Client(project=settings.bigquery_project)
