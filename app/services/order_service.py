from sqlalchemy.orm import Session

from app.repositories import order_repository, client_repository
from app.schemas.order import OrderCreate, OrderUpdate


def create_order(db: Session, order_data: OrderCreate):
    client = client_repository.get_client_by_id(
        db, order_data.client_id
    )

    if not client:
        raise ValueError("Client introuvable")

    return order_repository.create_order(db, order_data)


def get_orders(
    db: Session,
    skip: int = 0,
    limit: int = 10,
):
    return order_repository.get_orders(
        db,
        skip=skip,
        limit=limit,
    )


def get_order(db: Session, order_id: int):
    order = order_repository.get_order_by_id(db, order_id)

    if not order:
        raise ValueError("Commande introuvable")

    return order


def get_orders_by_client(db: Session, client_id: int):
    client = client_repository.get_client_by_id(db, client_id)

    if not client:
        raise ValueError("Client introuvable")

    return order_repository.get_orders_by_client(db, client_id)


def update_order(db: Session, order_id: int, order_data: OrderUpdate):
    order = get_order(db, order_id)
    return order_repository.update_order(db, order, order_data)


def delete_order(db: Session, order_id: int):
    order = get_order(db, order_id)
    order_repository.delete_order(db, order)
