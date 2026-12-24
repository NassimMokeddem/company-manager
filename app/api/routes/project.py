from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.project import (
    ProjectCreate,
    ProjectUpdate,
    ProjectResponse,
)
from app.services import project_service
from app.dependencies import get_current_user, require_admin


router = APIRouter(
    prefix="/projects",
    tags=["Projects"],
    dependencies=[Depends(get_current_user)],
)


@router.post(
    "/",
    response_model=ProjectResponse,
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(require_admin)],
)
def create_project(
    project_data: ProjectCreate,
    db: Session = Depends(get_db),
):
    return project_service.create_project(db, project_data)


@router.get("/", response_model=list[ProjectResponse])
def read_projects(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=100),
    db: Session = Depends(get_db),
):
    return project_service.get_projects(
        db,
        skip=skip,
        limit=limit,
    )


@router.get("/{project_id}", response_model=ProjectResponse)
def get_project(
    project_id: int,
    db: Session = Depends(get_db),
):
    try:
        return project_service.get_project(db, project_id)
    except ValueError as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.patch(
    "/{project_id}",
    response_model=ProjectResponse,
    dependencies=[Depends(require_admin)],
)
def update_project(
    project_id: int,
    project_data: ProjectUpdate,
    db: Session = Depends(get_db),
):
    try:
        return project_service.update_project(
            db, project_id, project_data
        )
    except ValueError as error:
        message = str(error)
        code = 404 if message == "Projet introuvable" else 422
        raise HTTPException(status_code=code, detail=message)


@router.delete(
    "/{project_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    dependencies=[Depends(require_admin)],
)
def delete_project(
    project_id: int,
    db: Session = Depends(get_db),
):
    try:
        project_service.delete_project(db, project_id)
    except ValueError as error:
        raise HTTPException(status_code=404, detail=str(error))
