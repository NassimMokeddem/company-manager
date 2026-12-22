def test_create_client(admin_client):
    response = admin_client.post(
        "/clients/",
        json={"name": "Toto", "email": "toto@gmail.com"},
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Toto"
    assert response.json()["email"] == "toto@gmail.com"


def test_duplicate_email(admin_client):
    payload = {"name": "Toto", "email": "toto@gmail.com"}

    first_response = admin_client.post("/clients/", json=payload)
    second_response = admin_client.post("/clients/", json=payload)

    assert first_response.status_code == 201
    assert second_response.status_code == 409


def test_invalid_email(admin_client):
    response = admin_client.post(
        "/clients/",
        json={"name": "Toto", "email": "email-invalide"},
    )

    assert response.status_code == 422


def test_get_clients(admin_client):
    admin_client.post(
        "/clients/",
        json={"name": "Toto", "email": "toto@gmail.com"},
    )

    response = admin_client.get("/clients/")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_unknown_client(admin_client):
    response = admin_client.get("/clients/999")

    assert response.status_code == 404


def test_update_client(admin_client):
    created = admin_client.post(
        "/clients/",
        json={"name": "Toto", "email": "toto@gmail.com"},
    )
    client_id = created.json()["id"]

    response = admin_client.put(
        f"/clients/{client_id}",
        json={"name": "Toto Modifié"},
    )

    assert response.status_code == 200
    assert response.json()["name"] == "Toto Modifié"


def test_delete_client(admin_client):
    created = admin_client.post(
        "/clients/",
        json={"name": "Toto", "email": "toto@gmail.com"},
    )
    client_id = created.json()["id"]

    response = admin_client.delete(f"/clients/{client_id}")

    assert response.status_code == 204
    assert admin_client.get(f"/clients/{client_id}").status_code == 404
