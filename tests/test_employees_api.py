def test_create_employee(admin_client):
    response = admin_client.post(
        "/employees/",
        json={
            "name": "Alice Martin",
            "email": "alice@example.com",
            "job_title": "Développeuse Python",
        },
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Alice Martin"


def test_duplicate_employee_email(admin_client):
    payload = {
        "name": "Alice Martin",
        "email": "alice@example.com",
        "job_title": "Développeuse Python",
    }

    admin_client.post("/employees/", json=payload)
    response = admin_client.post("/employees/", json=payload)

    assert response.status_code == 409


def test_get_employees(admin_client):
    admin_client.post(
        "/employees/",
        json={
            "name": "Alice Martin",
            "email": "alice@example.com",
            "job_title": "Développeuse Python",
        },
    )

    response = admin_client.get("/employees/")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_unknown_employee(admin_client):
    response = admin_client.get("/employees/999")

    assert response.status_code == 404


def test_update_employee(admin_client):
    created = admin_client.post(
        "/employees/",
        json={
            "name": "Alice Martin",
            "email": "alice@example.com",
            "job_title": "Développeuse Python",
        },
    )

    employee_id = created.json()["id"]

    response = admin_client.patch(
        f"/employees/{employee_id}",
        json={"job_title": "Senior Python Developer"},
    )

    assert response.status_code == 200
    assert response.json()["job_title"] == "Senior Python Developer"


def test_delete_employee(admin_client):
    created = admin_client.post(
        "/employees/",
        json={
            "name": "Alice Martin",
            "email": "alice@example.com",
            "job_title": "Développeuse Python",
        },
    )

    employee_id = created.json()["id"]

    response = admin_client.delete(f"/employees/{employee_id}")

    assert response.status_code == 204
    assert admin_client.get(f"/employees/{employee_id}").status_code == 404


def test_create_employee_with_phone(admin_client):
    response = admin_client.post(
        "/employees/",
        json={
            "name": "Jean Dupont",
            "email": "jean@example.com",
            "job_title": "Backend Developer",
            "phone": "+33612345678",
        },
    )

    assert response.status_code == 201
    data = response.json()

    assert data["name"] == "Jean Dupont"
    assert data["phone"] == "+33612345678"


def test_create_employee_without_phone(admin_client):
    response = admin_client.post(
        "/employees/",
        json={
            "name": "Marie Martin",
            "email": "marie@example.com",
            "job_title": "Project Manager",
        },
    )

    assert response.status_code == 201
    data = response.json()

    assert data["name"] == "Marie Martin"
    assert data["phone"] is None


def test_update_employee_phone(admin_client):
    create_response = admin_client.post(
        "/employees/",
        json={
            "name": "Paul Bernard",
            "email": "paul@example.com",
            "job_title": "Developer",
            "phone": "+33611111111",
        },
    )

    employee_id = create_response.json()["id"]

    response = admin_client.patch(
        f"/employees/{employee_id}",
        json={"phone": "+33622222222"},
    )

    assert response.status_code == 200
    assert response.json()["phone"] == "+33622222222"


def test_get_employees_with_limit(admin_client):
    for i in range(3):
        admin_client.post(
            "/employees/",
            json={
                "name": f"Employee {i}",
                "email": f"employee{i}@example.com",
                "job_title": "Developer",
            },
        )

    response = admin_client.get("/employees/?limit=2")

    assert response.status_code == 200
    assert len(response.json()) == 2


def test_get_employees_with_skip(admin_client):
    for i in range(3):
        admin_client.post(
            "/employees/",
            json={
                "name": f"Employee {i}",
                "email": f"employee{i}@example.com",
                "job_title": "Developer",
            },
        )

    response = admin_client.get("/employees/?skip=1&limit=2")

    assert response.status_code == 200
    assert len(response.json()) == 2
    assert response.json()[0]["name"] == "Employee 1"


def test_get_employees_rejects_invalid_limit(auth_client):
    response = auth_client.get("/employees/?limit=200")

    assert response.status_code == 422


def test_get_employees_rejects_negative_skip(auth_client):
    response = auth_client.get("/employees/?skip=-1")

    assert response.status_code == 422


def test_update_employee_with_duplicate_email_returns_409(admin_client):
    first = admin_client.post(
        "/employees/",
        json={
            "name": "Alice Martin",
            "email": "alice@example.com",
            "job_title": "Developer",
        },
    )

    second = admin_client.post(
        "/employees/",
        json={
            "name": "Bob Martin",
            "email": "bob@example.com",
            "job_title": "Developer",
        },
    )

    employee_id = second.json()["id"]

    response = admin_client.patch(
        f"/employees/{employee_id}",
        json={"email": "alice@example.com"},
    )

    assert response.status_code == 409