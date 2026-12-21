from sqlalchemy.orm import Session

from app.repositories import user_repository
from app.security import hash_password, verify_password


def register_user(db: Session, email: str, password: str):
    existing_user = user_repository.get_user_by_email(db, email)

    if existing_user:
        raise ValueError("Cette adresse email est déjà utilisée")

    hashed_password = hash_password(password)

    return user_repository.create_user(
        db,
        email,
        hashed_password,
    )


def authenticate_user(db: Session, email: str, password: str):
    user = user_repository.get_user_by_email(db, email)

    if not user or not verify_password(password, user.hashed_password):
        return None

    if not user.is_active:
        return None

    return user
