from app.domain.models.role import Role
from tests.conftest import gateway_headers


def test_validation_error_does_not_leak_traceback(client):
    response = client.post(
        "/api/v1/logs",
        headers=gateway_headers("admin", Role.ADMIN),
        json={"level": "bad", "message": "", "source": ""},
    )
    assert response.status_code == 422
    assert "Traceback" not in response.text
    assert response.json()["error"]["request_id"]
