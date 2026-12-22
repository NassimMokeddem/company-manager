def test_user_can_read_clients(auth_client):
    response = auth_client.get("/clients/")
    assert response.status_code == 200


def test_user_cannot_create_client(auth_client):
    response = auth_client.post(
        "/clients/",
        json={
            "name": "Test Client",
            "email": "client@example.com",
        },
    )
    assert response.status_code == 403


def test_admin_can_create_client(admin_client):
    response = admin_client.post(
        "/clients/",
        json={
            "name": "Admin Client",
            "email": "admin.client@example.com",
        },
    )
    assert response.status_code == 201


def test_admin_can_read_clients(admin_client):
    response = admin_client.get("/clients/")
    assert response.status_code == 200


def test_user_cannot_update_client(auth_client, admin_client):
    # Un administrateur crée le client
    create_response = admin_client.post(
        "/clients/",
        json={
            "name": "Client à protéger",
            "email": "protected@example.com",
        },
    )
    assert create_response.status_code == 201
    client_id = create_response.json()["id"]

    # Un utilisateur classique tente de le modifier
    response = auth_client.put(
        f"/clients/{client_id}",
        json={"name": "Nom modifié"},
    )
    assert response.status_code == 403


def test_user_cannot_delete_client(auth_client, admin_client):
    # Un administrateur crée le client
    create_response = admin_client.post(
        "/clients/",
        json={
            "name": "Client à supprimer",
            "email": "delete@example.com",
        },
    )
    assert create_response.status_code == 201
    client_id = create_response.json()["id"]

    # Un utilisateur classique tente de le supprimer
    response = auth_client.delete(f"/clients/{client_id}")
    assert response.status_code == 403
