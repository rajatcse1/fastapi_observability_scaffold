from fastapi.testclient import TestClient

from app.core.app_factory import create_app


def test_get_current_user() -> None:
    client = TestClient(create_app())

    response = client.get(
        "/api/v1/users/me",
        headers={
            "x-tyk-user-id": "u1",
            "x-tyk-email": "u@example.com",
            "x-tyk-tenant-id": "t1",
            "x-tyk-roles": "admin,viewer",
        },
    )

    assert response.status_code == 200
    assert response.json() == {
        "user_id": "u1",
        "email": "u@example.com",
        "tenant_id": "t1",
        "roles": ["admin", "viewer"],
    }


def test_get_current_user_requires_identity() -> None:
    client = TestClient(create_app())

    response = client.get("/api/v1/users/me")

    assert response.status_code == 401
