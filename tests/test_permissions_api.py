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


def test_user_cannot_create_employee(auth_client):
    response = auth_client.post(
        "/employees/",
        json={
            "name": "Jean Dupont",
            "email": "jean@example.com",
            "job_title": "Développeur",
        },
    )
    assert response.status_code == 403


def test_user_cannot_update_employee(auth_client, admin_client):
    created = admin_client.post(
        "/employees/",
        json={
            "name": "Jean Dupont",
            "email": "jean@example.com",
            "job_title": "Développeur",
        },
    )
    assert created.status_code == 201
    employee_id = created.json()["id"]

    response = auth_client.patch(
        f"/employees/{employee_id}",
        json={"job_title": "Manager"},
    )
    assert response.status_code == 403


def test_user_cannot_delete_employee(auth_client, admin_client):
    created = admin_client.post(
        "/employees/",
        json={
            "name": "Jean Dupont",
            "email": "jean@example.com",
            "job_title": "Développeur",
        },
    )
    assert created.status_code == 201
    employee_id = created.json()["id"]

    response = auth_client.delete(f"/employees/{employee_id}")
    assert response.status_code == 403


def test_user_cannot_create_project(auth_client):
    response = auth_client.post(
        "/projects/",
        json={
            "name": "Projet confidentiel",
            "description": "Projet de test",
        },
    )
    assert response.status_code == 403


def test_user_cannot_update_project(auth_client, admin_client):
    created = admin_client.post(
        "/projects/",
        json={
            "name": "Projet confidentiel",
            "description": "Projet de test",
        },
    )
    assert created.status_code == 201
    project_id = created.json()["id"]

    response = auth_client.patch(
        f"/projects/{project_id}",
        json={"name": "Projet modifié"},
    )
    assert response.status_code == 403


def test_user_cannot_delete_project(auth_client, admin_client):
    created = admin_client.post(
        "/projects/",
        json={
            "name": "Projet à supprimer",
            "description": "Projet de test",
        },
    )
    assert created.status_code == 201
    project_id = created.json()["id"]

    response = auth_client.delete(f"/projects/{project_id}")
    assert response.status_code == 403

def test_user_cannot_create_order(auth_client, admin_client):
    client_response = admin_client.post(
        "/clients/",
        json={
            "name": "Client commande",
            "email": "order@example.com",
        },
    )
    assert client_response.status_code == 201
    client_id = client_response.json()["id"]

    response = auth_client.post(
        "/orders/",
        json={
            "amount": "1500.00",
            "client_id": client_id,
        },
    )
    assert response.status_code == 403


def test_user_cannot_update_order(auth_client, admin_client):
    client_response = admin_client.post(
        "/clients/",
        json={
            "name": "Client commande",
            "email": "order@example.com",
        },
    )
    assert client_response.status_code == 201
    client_id = client_response.json()["id"]

    order_response = admin_client.post(
        "/orders/",
        json={
            "amount": "1500.00",
            "client_id": client_id,
        },
    )
    assert order_response.status_code == 201
    order_id = order_response.json()["id"]

    response = auth_client.patch(
        f"/orders/{order_id}",
        json={"amount": "2000.00"},
    )
    assert response.status_code == 403


def test_user_cannot_delete_order(auth_client, admin_client):
    client_response = admin_client.post(
        "/clients/",
        json={
            "name": "Client commande",
            "email": "order@example.com",
        },
    )
    assert client_response.status_code == 201
    client_id = client_response.json()["id"]

    order_response = admin_client.post(
        "/orders/",
        json={
            "amount": "1500.00",
            "client_id": client_id,
        },
    )
    assert order_response.status_code == 201
    order_id = order_response.json()["id"]

    response = auth_client.delete(f"/orders/{order_id}")
    assert response.status_code == 403


def test_user_cannot_create_assignment(auth_client, admin_client):
    employee_response = admin_client.post(
        "/employees/",
        json={
            "name": "Marie Martin",
            "email": "marie@example.com",
            "job_title": "Développeuse",
        },
    )
    assert employee_response.status_code == 201
    employee_id = employee_response.json()["id"]

    project_response = admin_client.post(
        "/projects/",
        json={
            "name": "Projet affectation",
            "description": "Test des permissions",
        },
    )
    assert project_response.status_code == 201
    project_id = project_response.json()["id"]

    response = auth_client.post(
        f"/projects/{project_id}/employees",
        json={
            "employee_id": employee_id,
            "role": "Développeur",
        },
    )
    assert response.status_code == 403


def test_user_cannot_delete_assignment(auth_client, admin_client):
    employee_response = admin_client.post(
        "/employees/",
        json={
            "name": "Marie Martin",
            "email": "marie@example.com",
            "job_title": "Développeuse",
        },
    )
    assert employee_response.status_code == 201
    employee_id = employee_response.json()["id"]

    project_response = admin_client.post(
        "/projects/",
        json={
            "name": "Projet affectation",
            "description": "Test des permissions",
        },
    )
    assert project_response.status_code == 201
    project_id = project_response.json()["id"]

    assignment_response = admin_client.post(
        f"/projects/{project_id}/employees",
        json={
            "employee_id": employee_id,
            "role": "Développeur",
        },
    )
    assert assignment_response.status_code == 201

    response = auth_client.delete(
        f"/projects/{project_id}/employees/{employee_id}"
    )
    assert response.status_code == 403