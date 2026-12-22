def create_test_employee(auth_client):
    response = auth_client.post(
        "/employees/",
        json={
            "name": "Alice Martin",
            "email": "alice.assignment@example.com",
            "job_title": "Python Developer",
        },
    )
    assert response.status_code == 201
    return response.json()["id"]


def create_test_project(auth_client):
    response = auth_client.post(
        "/projects/",
        json={
            "name": "Company Manager",
            "description": "Gestion d'entreprise",
        },
    )
    assert response.status_code == 201
    return response.json()["id"]


def create_test_assignment(auth_client):
    employee_id = create_test_employee(auth_client)
    project_id = create_test_project(auth_client)

    response = auth_client.post(
        f"/projects/{project_id}/employees",
        json={
            "employee_id": employee_id,
            "role": "Developer",
        },
    )

    assert response.status_code == 201
    return employee_id, project_id


def test_create_assignment(auth_client):
    employee_id = create_test_employee(auth_client)
    project_id = create_test_project(auth_client)

    response = auth_client.post(
        f"/projects/{project_id}/employees",
        json={
            "employee_id": employee_id,
            "role": "Developer",
        },
    )

    assert response.status_code == 201
    assert response.json()["employee_id"] == employee_id
    assert response.json()["project_id"] == project_id
    assert response.json()["role"] == "Developer"


def test_duplicate_assignment(auth_client):
    employee_id, project_id = create_test_assignment(auth_client)

    response = auth_client.post(
        f"/projects/{project_id}/employees",
        json={
            "employee_id": employee_id,
            "role": "Developer",
        },
    )

    assert response.status_code == 409


def test_assignment_with_unknown_employee(auth_client):
    project_id = create_test_project(auth_client)

    response = auth_client.post(
        f"/projects/{project_id}/employees",
        json={
            "employee_id": 999,
            "role": "Developer",
        },
    )

    assert response.status_code == 404


def test_assignment_with_unknown_project(auth_client):
    employee_id = create_test_employee(auth_client)

    response = auth_client.post(
        "/projects/999/employees",
        json={
            "employee_id": employee_id,
            "role": "Developer",
        },
    )

    assert response.status_code == 404


def test_get_project_assignments(auth_client):
    employee_id, project_id = create_test_assignment(auth_client)

    response = auth_client.get(
        f"/projects/{project_id}/employees"
    )

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["employee_id"] == employee_id


def test_get_employee_assignments(auth_client):
    employee_id, project_id = create_test_assignment(auth_client)

    response = auth_client.get(
        f"/employees/{employee_id}/projects"
    )

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["project_id"] == project_id


def test_delete_assignment(auth_client):
    employee_id, project_id = create_test_assignment(auth_client)

    response = auth_client.delete(
        f"/projects/{project_id}/employees/{employee_id}"
    )

    assert response.status_code == 204

    assignments = auth_client.get(
        f"/projects/{project_id}/employees"
    )

    assert assignments.status_code == 200
    assert assignments.json() == []
