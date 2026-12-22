def test_clients_route_requires_authentication(client):
    response = client.get("/clients")
    assert response.status_code == 401


def test_employees_route_requires_authentication(client):
    response = client.get("/employees")
    assert response.status_code == 401


def test_projects_route_requires_authentication(client):
    response = client.get("/projects")
    assert response.status_code == 401


def test_orders_route_requires_authentication(client):
    response = client.get("/orders")
    assert response.status_code == 401
