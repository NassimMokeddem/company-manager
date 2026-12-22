from decimal import Decimal


def create_test_client(auth_client):
    response = auth_client.post(
        "/clients/",
        json={
            "name": "Alice Martin",
            "email": "alice.orders@example.com",
        },
    )
    assert response.status_code == 201
    return response.json()["id"]


def test_create_order(auth_client):
    client_id = create_test_client(auth_client)

    response = auth_client.post(
        "/orders/",
        json={"amount": "1250.50", "client_id": client_id},
    )

    assert response.status_code == 201
    assert Decimal(response.json()["amount"]) == Decimal("1250.50")
    assert response.json()["client_id"] == client_id


def test_create_order_with_unknown_client(auth_client):
    response = auth_client.post(
        "/orders/",
        json={"amount": "1250.50", "client_id": 999},
    )

    assert response.status_code == 404


def test_get_orders(auth_client):
    client_id = create_test_client(auth_client)

    auth_client.post(
        "/orders/",
        json={"amount": "500.00", "client_id": client_id},
    )

    response = auth_client.get("/orders/")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_orders_by_client(auth_client):
    client_id = create_test_client(auth_client)

    auth_client.post(
        "/orders/",
        json={"amount": "500.00", "client_id": client_id},
    )

    response = auth_client.get(f"/orders/client/{client_id}")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["client_id"] == client_id


def test_get_unknown_order(auth_client):
    response = auth_client.get("/orders/999")

    assert response.status_code == 404


def test_update_order(auth_client):
    client_id = create_test_client(auth_client)

    created = auth_client.post(
        "/orders/",
        json={"amount": "500.00", "client_id": client_id},
    )
    order_id = created.json()["id"]

    response = auth_client.patch(
        f"/orders/{order_id}",
        json={"amount": "1800.00"},
    )

    assert response.status_code == 200
    assert Decimal(response.json()["amount"]) == Decimal("1800.00")


def test_delete_order(auth_client):
    client_id = create_test_client(auth_client)

    created = auth_client.post(
        "/orders/",
        json={"amount": "500.00", "client_id": client_id},
    )
    order_id = created.json()["id"]

    response = auth_client.delete(f"/orders/{order_id}")

    assert response.status_code == 204
    assert auth_client.get(f"/orders/{order_id}").status_code == 404
