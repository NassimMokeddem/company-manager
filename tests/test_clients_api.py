def test_create_client(auth_client):
    response = auth_client.post(
        "/clients/",
        json={"name": "Toto", "email": "toto@gmail.com"},
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Toto"
    assert response.json()["email"] == "toto@gmail.com"


def test_duplicate_email(auth_client):
    payload = {"name": "Toto", "email": "toto@gmail.com"}

    first_response = auth_client.post("/clients/", json=payload)
    second_response = auth_client.post("/clients/", json=payload)

    assert first_response.status_code == 201
    assert second_response.status_code == 409


def test_invalid_email(auth_client):
    response = auth_client.post(
        "/clients/",
        json={"name": "Toto", "email": "email-invalide"},
    )

    assert response.status_code == 422


def test_get_clients(auth_client):
    auth_client.post(
        "/clients/",
        json={"name": "Toto", "email": "toto@gmail.com"},
    )

    response = auth_client.get("/clients/")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_unknown_client(auth_client):
    response = auth_client.get("/clients/999")

    assert response.status_code == 404


def test_update_client(auth_client):
    created = auth_client.post(
        "/clients/",
        json={"name": "Toto", "email": "toto@gmail.com"},
    )
    client_id = created.json()["id"]

    response = auth_client.put(
        f"/clients/{client_id}",
        json={"name": "Toto Modifié"},
    )

    assert response.status_code == 200
    assert response.json()["name"] == "Toto Modifié"


def test_delete_client(auth_client):
    created = auth_client.post(
        "/clients/",
        json={"name": "Toto", "email": "toto@gmail.com"},
    )
    client_id = created.json()["id"]

    response = auth_client.delete(f"/clients/{client_id}")

    assert response.status_code == 204
    assert auth_client.get(f"/clients/{client_id}").status_code == 404
