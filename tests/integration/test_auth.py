from tests.conftest import get_token


def test_current_user(client):
    token = get_token(client, "user", "UserPass123!")
    response = client.get(
        "/api/v1/users/me",
        headers={"Authorization": f"Bearer {token}"},
    )
    assert response.status_code == 200
    assert response.json()["username"] == "user"
