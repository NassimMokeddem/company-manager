from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.client import Client
from app.schemas.client import ClientCreate, ClientUpdate


def create_client(db: Session, client_data: ClientCreate):
    client = Client(**client_data.model_dump())

    db.add(client)
    db.commit()
    db.refresh(client)

    return client


def get_clients(
    db: Session,
    skip: int = 0,
    limit: int = 10,
):
    statement = (
        select(Client)
        .order_by(Client.id)
        .offset(skip)
        .limit(limit)
    )

    return db.scalars(statement).all()


def get_client_by_id(db: Session, client_id: int):
    return db.get(Client, client_id)


def update_client(db: Session, client: Client, client_data: ClientUpdate):
    update_data = client_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(client, key, value)

    db.commit()
    db.refresh(client)

    return client


def delete_client(db: Session, client: Client):
    db.delete(client)
    db.commit()


def get_client_by_email(db: Session, email: str):
    statement = select(Client).where(Client.email == email)
    return db.scalar(statement)