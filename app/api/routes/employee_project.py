from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.employee_project import (
    EmployeeProjectCreate,
    EmployeeProjectResponse,
)
from app.services import employee_project_service
from app.dependencies import get_current_user, require_admin


router = APIRouter(
    tags=["Assignments"],
    dependencies=[Depends(get_current_user)],
)


@router.post(
    "/projects/{project_id}/employees",
    response_model=EmployeeProjectResponse,
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(require_admin)],
)
def create_assignment(
    project_id: int,
    assignment_data: EmployeeProjectCreate,
    db: Session = Depends(get_db),
):
    try:
        return employee_project_service.create_assignment(
            db,
            project_id,
            assignment_data.employee_id,
            assignment_data.role,
        )
    except ValueError as error:
        message = str(error)
        code = 409 if "déjà affecté" in message else 404
        raise HTTPException(status_code=code, detail=message)


@router.get(
    "/projects/{project_id}/employees",
    response_model=list[EmployeeProjectResponse],
)
def get_project_assignments(
    project_id: int,
    db: Session = Depends(get_db),
):
    try:
        return employee_project_service.get_project_assignments(
            db, project_id
        )
    except ValueError as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.get(
    "/employees/{employee_id}/projects",
    response_model=list[EmployeeProjectResponse],
)
def get_employee_assignments(
    employee_id: int,
    db: Session = Depends(get_db),
):
    try:
        return employee_project_service.get_employee_assignments(
            db, employee_id
        )
    except ValueError as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.delete(
    "/projects/{project_id}/employees/{employee_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    dependencies=[Depends(require_admin)],
)
def delete_assignment(
    project_id: int,
    employee_id: int,
    db: Session = Depends(get_db),
):
    try:
        employee_project_service.delete_assignment(
            db, project_id, employee_id
        )
    except ValueError as error:
        raise HTTPException(status_code=404, detail=str(error))
