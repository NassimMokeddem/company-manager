from sqlalchemy.orm import Session

from app.repositories import client_repository
from app.schemas.client import ClientCreate, ClientUpdate


def create_client(db: Session, client_data: ClientCreate):
    existing_client = client_repository.get_client_by_email(
        db, client_data.email
    )

    if existing_client:
        raise ValueError("Cette adresse email est déjà utilisée")

    return client_repository.create_client(db, client_data)


def get_clients(
    db: Session,
    skip: int = 0,
    limit: int = 10,
):
    return client_repository.get_clients(
        db,
        skip=skip,
        limit=limit,
    )


def get_client(db: Session, client_id: int):
    client = client_repository.get_client_by_id(db, client_id)

    if not client:
        raise ValueError("Client introuvable")

    return client


def update_client(
    db: Session,
    client_id: int,
    client_data: ClientUpdate
):
    client = get_client(db, client_id)

    if client_data.email:
        existing_client = client_repository.get_client_by_email(
            db, client_data.email
        )

        if existing_client and existing_client.id != client_id:
            raise ValueError("Cette adresse email est déjà utilisée")

    return client_repository.update_client(db, client, client_data)


def delete_client(db: Session, client_id: int):
    client = get_client(db, client_id)
    client_repository.delete_client(db, client)
