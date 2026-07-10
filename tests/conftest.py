import os

import pytest
from fastapi.testclient import TestClient

from app.domain.models.role import Role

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


def gateway_headers(username: str, *roles: Role) -> dict[str, str]:
    return {
        "X-Authenticated-User": username,
        "X-Authenticated-User-Roles": ",".join(role.value for role in roles),
    }
