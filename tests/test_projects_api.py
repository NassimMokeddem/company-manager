def test_create_project(admin_client):
    response = admin_client.post(
        "/projects/",
        json={
            "name": "Company Manager API",
            "description": "Gestion d'entreprise",
        },
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Company Manager API"
    assert response.json()["status"] == "planned"


def test_get_projects(admin_client):
    admin_client.post(
        "/projects/",
        json={"name": "Projet A", "description": "Description A"},
    )

    response = admin_client.get("/projects/")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_unknown_project(admin_client):
    response = admin_client.get("/projects/999")

    assert response.status_code == 404


def test_update_project(admin_client):
    created = admin_client.post(
        "/projects/",
        json={"name": "Projet A"},
    )
    project_id = created.json()["id"]

    response = admin_client.patch(
        f"/projects/{project_id}",
        json={"status": "in_progress"},
    )

    assert response.status_code == 200
    assert response.json()["status"] == "in_progress"


def test_invalid_project_status(admin_client):
    created = admin_client.post(
        "/projects/",
        json={"name": "Projet A"},
    )
    project_id = created.json()["id"]

    response = admin_client.patch(
        f"/projects/{project_id}",
        json={"status": "unknown"},
    )

    assert response.status_code == 422


def test_delete_project(admin_client):
    created = admin_client.post(
        "/projects/",
        json={"name": "Projet A"},
    )
    project_id = created.json()["id"]

    response = admin_client.delete(f"/projects/{project_id}")

    assert response.status_code == 204
    assert admin_client.get(f"/projects/{project_id}").status_code == 404


def test_get_projects_with_limit(admin_client):
    for i in range(3):
        admin_client.post(
            "/projects/",
            json={
                "name": f"Project {i}",
                "description": "Test project",
            },
        )

    response = admin_client.get("/projects/?limit=2")

    assert response.status_code == 200
    assert len(response.json()) == 2


def test_get_projects_with_skip(admin_client):
    for i in range(3):
        admin_client.post(
            "/projects/",
            json={
                "name": f"Project {i}",
                "description": "Test project",
            },
        )

    response = admin_client.get("/projects/?skip=1&limit=2")

    assert response.status_code == 200
    assert len(response.json()) == 2
    assert response.json()[0]["name"] == "Project 1"


def test_get_projects_rejects_invalid_limit(auth_client):
    response = auth_client.get("/projects/?limit=200")

    assert response.status_code == 422


def test_get_projects_rejects_negative_skip(auth_client):
    response = auth_client.get("/projects/?skip=-1")

    assert response.status_code == 422


def test_update_project_with_invalid_status_returns_422(admin_client):
    created = admin_client.post(
        "/projects/",
        json={"name": "Projet A"},
    )

    project_id = created.json()["id"]

    response = admin_client.patch(
        f"/projects/{project_id}",
        json={"status": "cancelled"},
    )

    assert response.status_code == 422