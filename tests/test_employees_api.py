def test_create_employee(client):
    response = client.post(
        "/employees/",
        json={
            "name": "Alice Martin",
            "email": "alice@example.com",
            "job_title": "Développeuse Python",
        },
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Alice Martin"


def test_duplicate_employee_email(client):
    payload = {
        "name": "Alice Martin",
        "email": "alice@example.com",
        "job_title": "Développeuse Python",
    }

    client.post("/employees/", json=payload)
    response = client.post("/employees/", json=payload)

    assert response.status_code == 409


def test_get_employees(client):
    client.post(
        "/employees/",
        json={
            "name": "Alice Martin",
            "email": "alice@example.com",
            "job_title": "Développeuse Python",
        },
    )

    response = client.get("/employees/")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_unknown_employee(client):
    response = client.get("/employees/999")

    assert response.status_code == 404


def test_update_employee(client):
    created = client.post(
        "/employees/",
        json={
            "name": "Alice Martin",
            "email": "alice@example.com",
            "job_title": "Développeuse Python",
        },
    )

    employee_id = created.json()["id"]

    response = client.patch(
        f"/employees/{employee_id}",
        json={"job_title": "Senior Python Developer"},
    )

    assert response.status_code == 200
    assert response.json()["job_title"] == "Senior Python Developer"


def test_delete_employee(client):
    created = client.post(
        "/employees/",
        json={
            "name": "Alice Martin",
            "email": "alice@example.com",
            "job_title": "Développeuse Python",
        },
    )

    employee_id = created.json()["id"]

    response = client.delete(f"/employees/{employee_id}")

    assert response.status_code == 204
    assert client.get(f"/employees/{employee_id}").status_code == 404
