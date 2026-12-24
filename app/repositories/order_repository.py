from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.order import Order
from app.schemas.order import OrderCreate, OrderUpdate


def create_order(db: Session, order_data: OrderCreate):
    order = Order(**order_data.model_dump())
    db.add(order)
    db.commit()
    db.refresh(order)
    return order


def get_orders(
    db: Session,
    skip: int = 0,
    limit: int = 10,
):
    statement = (
        select(Order)
        .order_by(Order.id)
        .offset(skip)
        .limit(limit)
    )
    return db.scalars(statement).all()


def get_order_by_id(db: Session, order_id: int):
    return db.get(Order, order_id)


def get_orders_by_client(db: Session, client_id: int):
    statement = (
        select(Order)
        .where(Order.client_id == client_id)
        .order_by(Order.id)
    )
    return db.scalars(statement).all()


def update_order(db: Session, order: Order, order_data: OrderUpdate):
    update_data = order_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(order, key, value)

    db.commit()
    db.refresh(order)
    return order


def delete_order(db: Session, order: Order):
    db.delete(order)
    db.commit()
