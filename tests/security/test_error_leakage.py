from tests.conftest import get_token


def test_validation_error_does_not_leak_traceback(client):
    token = get_token(client, "admin", "AdminPass123!")
    response = client.post(
        "/api/v1/logs",
        headers={"Authorization": f"Bearer {token}"},
        json={"level": "bad", "message": "", "source": ""},
    )
    assert response.status_code == 422
    assert "Traceback" not in response.text
    assert response.json()["error"]["request_id"]
