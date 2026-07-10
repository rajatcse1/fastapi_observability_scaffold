import os

import pytest
from fastapi.testclient import TestClient

os.environ["POSTGRES_ENABLED"] = "false"
os.environ["BIGQUERY_ENABLED"] = "false"
os.environ["JWT_SECRET"] = "test-secret-that-is-at-least-32-characters"

from app.core.config import get_settings
from app.main import create_app


@pytest.fixture()
def client():
    get_settings.cache_clear()
    with TestClient(create_app()) as test_client:
        yield test_client


def get_token(client: TestClient, username: str, password: str) -> str:
    response = client.post(
        "/api/v1/auth/token",
        data={"username": username, "password": password},
    )
    assert response.status_code == 200, response.text
    return response.json()["access_token"]
