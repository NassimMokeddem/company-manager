def test_create_project(auth_client):
    response = auth_client.post(
        "/projects/",
        json={
            "name": "Company Manager API",
            "description": "Gestion d'entreprise",
        },
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Company Manager API"
    assert response.json()["status"] == "planned"


def test_get_projects(auth_client):
    auth_client.post(
        "/projects/",
        json={"name": "Projet A", "description": "Description A"},
    )

    response = auth_client.get("/projects/")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_unknown_project(auth_client):
    response = auth_client.get("/projects/999")

    assert response.status_code == 404


def test_update_project(auth_client):
    created = auth_client.post(
        "/projects/",
        json={"name": "Projet A"},
    )
    project_id = created.json()["id"]

    response = auth_client.patch(
        f"/projects/{project_id}",
        json={"status": "in_progress"},
    )

    assert response.status_code == 200
    assert response.json()["status"] == "in_progress"


def test_invalid_project_status(auth_client):
    created = auth_client.post(
        "/projects/",
        json={"name": "Projet A"},
    )
    project_id = created.json()["id"]

    response = auth_client.patch(
        f"/projects/{project_id}",
        json={"status": "unknown"},
    )

    assert response.status_code == 422


def test_delete_project(auth_client):
    created = auth_client.post(
        "/projects/",
        json={"name": "Projet A"},
    )
    project_id = created.json()["id"]

    response = auth_client.delete(f"/projects/{project_id}")

    assert response.status_code == 204
    assert auth_client.get(f"/projects/{project_id}").status_code == 404
