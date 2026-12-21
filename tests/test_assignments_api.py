
def create_test_employee(client):
    response = client.post(
        "/employees/",
        json={
            "name": "Alice Martin",
            "email": "alice.assignment@example.com",
            "job_title": "Python Developer",
        },
    )
    assert response.status_code == 201
    return response.json()["id"]


def create_test_project(client):
    response = client.post(
        "/projects/",
        json={
            "name": "Company Manager",
            "description": "Gestion d'entreprise",
        },
    )
    assert response.status_code == 201
    return response.json()["id"]


def create_test_assignment(client):
    employee_id = create_test_employee(client)
    project_id = create_test_project(client)

    response = client.post(
        f"/projects/{project_id}/employees",
        json={
            "employee_id": employee_id,
            "role": "Developer",
        },
    )

    assert response.status_code == 201
    return employee_id, project_id


def test_create_assignment(client):
    employee_id = create_test_employee(client)
    project_id = create_test_project(client)

    response = client.post(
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


def test_duplicate_assignment(client):
    employee_id, project_id = create_test_assignment(client)

    response = client.post(
        f"/projects/{project_id}/employees",
        json={
            "employee_id": employee_id,
            "role": "Developer",
        },
    )

    assert response.status_code == 409


def test_assignment_with_unknown_employee(client):
    project_id = create_test_project(client)

    response = client.post(
        f"/projects/{project_id}/employees",
        json={
            "employee_id": 999,
            "role": "Developer",
        },
    )

    assert response.status_code == 404


def test_assignment_with_unknown_project(client):
    employee_id = create_test_employee(client)

    response = client.post(
        "/projects/999/employees",
        json={
            "employee_id": employee_id,
            "role": "Developer",
        },
    )

    assert response.status_code == 404


def test_get_project_assignments(client):
    employee_id, project_id = create_test_assignment(client)

    response = client.get(
        f"/projects/{project_id}/employees"
    )

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["employee_id"] == employee_id


def test_get_employee_assignments(client):
    employee_id, project_id = create_test_assignment(client)

    response = client.get(
        f"/employees/{employee_id}/projects"
    )

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["project_id"] == project_id


def test_delete_assignment(client):
    employee_id, project_id = create_test_assignment(client)

    response = client.delete(
        f"/projects/{project_id}/employees/{employee_id}"
    )

    assert response.status_code == 204

    assignments = client.get(
        f"/projects/{project_id}/employees"
    )

    assert assignments.status_code == 200
    assert assignments.json() == []
