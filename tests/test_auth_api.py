def register_user(client):
    return client.post(
        "/auth/register",
        json={
            "email": "alice@example.com",
            "password": "MotDePasse123!",
        },
    )


def login_user(client):
    return client.post(
        "/auth/login",
        data={
            "username": "alice@example.com",
            "password": "MotDePasse123!",
        },
    )


def test_register_user(client):
    response = register_user(client)

    assert response.status_code == 201
    assert response.json()["email"] == "alice@example.com"
    assert "hashed_password" not in response.json()


def test_register_duplicate_user(client):
    register_user(client)

    response = register_user(client)

    assert response.status_code == 409


def test_login_user(client):
    register_user(client)

    response = login_user(client)

    assert response.status_code == 200
    assert "access_token" in response.json()
    assert response.json()["token_type"] == "bearer"


def test_login_with_wrong_password(client):
    register_user(client)

    response = client.post(
        "/auth/login",
        data={
            "username": "alice@example.com",
            "password": "MauvaisMotDePasse",
        },
    )

    assert response.status_code == 401


def test_get_me_without_token(client):
    response = client.get("/auth/me")

    assert response.status_code == 401


def test_get_me_with_token(client):
    register_user(client)
    login_response = login_user(client)
    token = login_response.json()["access_token"]

    response = client.get(
        "/auth/me",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 200
    assert response.json()["email"] == "alice@example.com"
    assert response.json()["role"] == "user"
