from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.employee import Employee
from app.schemas.employee import EmployeeCreate, EmployeeUpdate


def create_employee(db: Session, employee_data: EmployeeCreate):
    employee = Employee(**employee_data.model_dump())
    db.add(employee)
    db.commit()
    db.refresh(employee)
    return employee


def get_employees(
    db: Session,
    skip: int = 0,
    limit: int = 10,
):
    statement = (
        select(Employee)
        .order_by(Employee.id)
        .offset(skip)
        .limit(limit)
    )
    return db.scalars(statement).all()


def get_employee_by_id(db: Session, employee_id: int):
    return db.get(Employee, employee_id)


def get_employee_by_email(db: Session, email: str):
    statement = select(Employee).where(Employee.email == email)
    return db.scalar(statement)


def update_employee(
    db: Session,
    employee: Employee,
    employee_data: EmployeeUpdate,
):
    update_data = employee_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(employee, key, value)

    db.commit()
    db.refresh(employee)
    return employee


def delete_employee(db: Session, employee: Employee):
    db.delete(employee)
    db.commit()
