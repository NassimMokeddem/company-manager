from sqlalchemy.orm import Session

from app.repositories import project_repository
from app.schemas.project import ProjectCreate, ProjectUpdate


VALID_STATUSES = {"planned", "in_progress", "completed"}


def validate_status(status: str):
    if status not in VALID_STATUSES:
        raise ValueError("Statut de projet invalide")


def create_project(db: Session, project_data: ProjectCreate):
    return project_repository.create_project(db, project_data)


def get_projects(
    db: Session,
    skip: int = 0,
    limit: int = 10,
):
    return project_repository.get_projects(
        db,
        skip=skip,
        limit=limit,
    )


def get_project(db: Session, project_id: int):
    project = project_repository.get_project_by_id(db, project_id)

    if not project:
        raise ValueError("Projet introuvable")

    return project


def update_project(
    db: Session,
    project_id: int,
    project_data: ProjectUpdate,
):
    project = get_project(db, project_id)

    if project_data.status is not None:
        validate_status(project_data.status)

    return project_repository.update_project(
        db, project, project_data
    )


def delete_project(db: Session, project_id: int):
    project = get_project(db, project_id)
    project_repository.delete_project(db, project)
