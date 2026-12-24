from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.employee import (
    EmployeeCreate,
    EmployeeUpdate,
    EmployeeResponse,
)
from app.services import employee_service
from app.dependencies import get_current_user, require_admin


router = APIRouter(
    prefix="/employees",
    tags=["Employees"],
    dependencies=[Depends(get_current_user)],
)


@router.post("/", response_model=EmployeeResponse, status_code=201, dependencies=[Depends(require_admin)])
def create_employee(
    employee_data: EmployeeCreate,
    db: Session = Depends(get_db),
):
    try:
        return employee_service.create_employee(db, employee_data)
    except ValueError as error:
        raise HTTPException(status_code=409, detail=str(error))


@router.get("/", response_model=list[EmployeeResponse])
def read_employees(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=100),
    db: Session = Depends(get_db),
):
    return employee_service.get_employees(
        db,
        skip=skip,
        limit=limit,
    )


@router.get("/{employee_id}", response_model=EmployeeResponse)
def get_employee(
    employee_id: int,
    db: Session = Depends(get_db),
):
    try:
        return employee_service.get_employee(db, employee_id)
    except ValueError as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.patch(
    "/{employee_id}",
    response_model=EmployeeResponse,
    dependencies=[Depends(require_admin)],
)
def update_employee(
    employee_id: int,
    employee_data: EmployeeUpdate,
    db: Session = Depends(get_db),
):
    try:
        return employee_service.update_employee(
            db, employee_id, employee_data
        )
    except ValueError as error:
        message = str(error)
        code = 404 if message == "Employé introuvable" else 409
        raise HTTPException(status_code=code, detail=message)


@router.delete(
    "/{employee_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    dependencies=[Depends(require_admin)],
)
def delete_employee(
    employee_id: int,
    db: Session = Depends(get_db),
):
    try:
        employee_service.delete_employee(db, employee_id)
    except ValueError as error:
        raise HTTPException(status_code=404, detail=str(error))
