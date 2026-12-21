from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.employee_project import EmployeeProject


def create_assignment(
    db: Session,
    employee_id: int,
    project_id: int,
    role: str,
):
    assignment = EmployeeProject(
        employee_id=employee_id,
        project_id=project_id,
        role=role,
    )

    db.add(assignment)
    db.commit()
    db.refresh(assignment)

    return assignment


def get_project_assignments(db: Session, project_id: int):
    statement = select(EmployeeProject).where(
        EmployeeProject.project_id == project_id
    )
    return db.scalars(statement).all()


def get_employee_assignments(db: Session, employee_id: int):
    statement = select(EmployeeProject).where(
        EmployeeProject.employee_id == employee_id
    )
    return db.scalars(statement).all()


def get_assignment(
    db: Session,
    employee_id: int,
    project_id: int,
):
    statement = select(EmployeeProject).where(
        EmployeeProject.employee_id == employee_id,
        EmployeeProject.project_id == project_id,
    )
    return db.scalar(statement)


def delete_assignment(db: Session, assignment: EmployeeProject):
    db.delete(assignment)
    db.commit()
