from sqlalchemy.orm import Session

from app.repositories import (
    employee_repository,
    project_repository,
    employee_project_repository,
)


def create_assignment(
    db: Session,
    project_id: int,
    employee_id: int,
    role: str,
):
    project = project_repository.get_project_by_id(db, project_id)

    if not project:
        raise ValueError("Projet introuvable")

    employee = employee_repository.get_employee_by_id(
        db, employee_id
    )

    if not employee:
        raise ValueError("Employé introuvable")

    existing = employee_project_repository.get_assignment(
        db, employee_id, project_id
    )

    if existing:
        raise ValueError("Cet employé est déjà affecté à ce projet")

    return employee_project_repository.create_assignment(
        db, employee_id, project_id, role
    )


def get_project_assignments(db: Session, project_id: int):
    project = project_repository.get_project_by_id(db, project_id)

    if not project:
        raise ValueError("Projet introuvable")

    return employee_project_repository.get_project_assignments(
        db, project_id
    )


def get_employee_assignments(db: Session, employee_id: int):
    employee = employee_repository.get_employee_by_id(
        db, employee_id
    )

    if not employee:
        raise ValueError("Employé introuvable")

    return employee_project_repository.get_employee_assignments(
        db, employee_id
    )


def delete_assignment(
    db: Session,
    project_id: int,
    employee_id: int,
):
    assignment = employee_project_repository.get_assignment(
        db, employee_id, project_id
    )

    if not assignment:
        raise ValueError("Affectation introuvable")

    employee_project_repository.delete_assignment(db, assignment)
