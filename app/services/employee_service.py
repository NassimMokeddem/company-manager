from sqlalchemy.orm import Session

from app.repositories import employee_repository
from app.schemas.employee import EmployeeCreate, EmployeeUpdate


def create_employee(db: Session, employee_data: EmployeeCreate):
    existing = employee_repository.get_employee_by_email(
        db, employee_data.email
    )

    if existing:
        raise ValueError("Cette adresse email est déjà utilisée")

    return employee_repository.create_employee(db, employee_data)


def get_employees(
    db: Session,
    skip: int = 0,
    limit: int = 10,
):
    return employee_repository.get_employees(
        db,
        skip=skip,
        limit=limit,
    )


def get_employee(db: Session, employee_id: int):
    employee = employee_repository.get_employee_by_id(db, employee_id)

    if not employee:
        raise ValueError("Employé introuvable")

    return employee


def update_employee(
    db: Session,
    employee_id: int,
    employee_data: EmployeeUpdate,
):
    employee = get_employee(db, employee_id)

    if employee_data.email:
        existing = employee_repository.get_employee_by_email(
            db, employee_data.email
        )

        if existing and existing.id != employee_id:
            raise ValueError("Cette adresse email est déjà utilisée")

    return employee_repository.update_employee(
        db, employee, employee_data
    )


def delete_employee(db: Session, employee_id: int):
    employee = get_employee(db, employee_id)
    employee_repository.delete_employee(db, employee)
