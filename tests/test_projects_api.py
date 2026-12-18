def test_create_project(client):
    response = client.post(
        "/projects/",
        json={
            "name": "Company Manager API",
            "description": "Gestion d'entreprise",
        },
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Company Manager API"
    assert response.json()["status"] == "planned"


def test_get_projects(client):
    client.post(
        "/projects/",
        json={"name": "Projet A", "description": "Description A"},
    )

    response = client.get("/projects/")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_unknown_project(client):
    response = client.get("/projects/999")

    assert response.status_code == 404


def test_update_project(client):
    created = client.post(
        "/projects/",
        json={"name": "Projet A"},
    )
    project_id = created.json()["id"]

    response = client.patch(
        f"/projects/{project_id}",
        json={"status": "in_progress"},
    )

    assert response.status_code == 200
    assert response.json()["status"] == "in_progress"


def test_invalid_project_status(client):
    created = client.post(
        "/projects/",
        json={"name": "Projet A"},
    )
    project_id = created.json()["id"]

    response = client.patch(
        f"/projects/{project_id}",
        json={"status": "unknown"},
    )

    assert response.status_code == 422


def test_delete_project(client):
    created = client.post(
        "/projects/",
        json={"name": "Projet A"},
    )
    project_id = created.json()["id"]

    response = client.delete(f"/projects/{project_id}")

    assert response.status_code == 204
    assert client.get(f"/projects/{project_id}").status_code == 404
