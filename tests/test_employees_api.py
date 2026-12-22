def test_create_employee(auth_client):
    response = auth_client.post(
        "/employees/",
        json={
            "name": "Alice Martin",
            "email": "alice@example.com",
            "job_title": "Développeuse Python",
        },
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Alice Martin"


def test_duplicate_employee_email(auth_client):
    payload = {
        "name": "Alice Martin",
        "email": "alice@example.com",
        "job_title": "Développeuse Python",
    }

    auth_client.post("/employees/", json=payload)
    response = auth_client.post("/employees/", json=payload)

    assert response.status_code == 409


def test_get_employees(auth_client):
    auth_client.post(
        "/employees/",
        json={
            "name": "Alice Martin",
            "email": "alice@example.com",
            "job_title": "Développeuse Python",
        },
    )

    response = auth_client.get("/employees/")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_unknown_employee(auth_client):
    response = auth_client.get("/employees/999")

    assert response.status_code == 404


def test_update_employee(auth_client):
    created = auth_client.post(
        "/employees/",
        json={
            "name": "Alice Martin",
            "email": "alice@example.com",
            "job_title": "Développeuse Python",
        },
    )

    employee_id = created.json()["id"]

    response = auth_client.patch(
        f"/employees/{employee_id}",
        json={"job_title": "Senior Python Developer"},
    )

    assert response.status_code == 200
    assert response.json()["job_title"] == "Senior Python Developer"


def test_delete_employee(auth_client):
    created = auth_client.post(
        "/employees/",
        json={
            "name": "Alice Martin",
            "email": "alice@example.com",
            "job_title": "Développeuse Python",
        },
    )

    employee_id = created.json()["id"]

    response = auth_client.delete(f"/employees/{employee_id}")

    assert response.status_code == 204
    assert auth_client.get(f"/employees/{employee_id}").status_code == 404
