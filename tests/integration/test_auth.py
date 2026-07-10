from app.domain.models.role import Role
from tests.conftest import gateway_headers


def test_current_user(client):
    response = client.get(
        "/api/v1/users/me",
        headers=gateway_headers("user", Role.USER),
    )
    assert response.status_code == 200
    assert response.json()["username"] == "user"
