from app.domain.models.role import Role
from tests.conftest import gateway_headers


def test_admin_can_create_and_read_logs(client):
    headers = gateway_headers("admin", Role.ADMIN)

    created = client.post(
        "/api/v1/logs",
        headers=headers,
        json={
            "level": "error",
            "message": "Test error",
            "source": "pytest",
            "metadata": {"case": "integration"},
        },
    )
    assert created.status_code == 201
    assert created.json()["level"] == "ERROR"

    listed = client.get("/api/v1/logs", headers=headers)
    assert listed.status_code == 200
    assert len(listed.json()) == 1


def test_user_cannot_read_logs(client):
    response = client.get(
        "/api/v1/logs",
        headers=gateway_headers("user", Role.USER),
    )
    assert response.status_code == 403
    assert response.json()["error"]["code"] == "PERMISSION_DENIED"
