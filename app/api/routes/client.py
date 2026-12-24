from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.client import (
    ClientCreate, 
    ClientUpdate, 
    ClientResponse
)
from app.services import client_service
from app.dependencies import get_current_user, require_admin


router = APIRouter(
    prefix="/clients",
    tags=["Clients"],
    dependencies=[Depends(get_current_user)],
)


@router.post(
    "/",
    response_model=ClientResponse,
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(require_admin)],
)
def create_client(client_data: ClientCreate, db: Session = Depends(get_db)):
    try:
        return client_service.create_client(db, client_data)
    except ValueError as error:
        raise HTTPException(status_code=409, detail=str(error))


@router.get("/", response_model=list[ClientResponse])
def read_clients(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=100),
    db: Session = Depends(get_db),
):
    return client_service.get_clients(
        db,
        skip=skip,
        limit=limit,
    )

@router.get("/{client_id}", response_model=ClientResponse)
def get_client(client_id: int, db: Session = Depends(get_db)):
    try:
        return client_service.get_client(db, client_id)
    except ValueError as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.put("/{client_id}", response_model=ClientResponse, dependencies=[Depends(require_admin)],)
def update_client(
    client_id: int,
    client_data: ClientUpdate,
    db: Session = Depends(get_db)
):
    try:
        return client_service.update_client(db, client_id, client_data)
    except ValueError as error:
        message = str(error)
        code = 404 if message == "Client introuvable" else 409
        raise HTTPException(status_code=code, detail=message)


@router.delete("/{client_id}", status_code=status.HTTP_204_NO_CONTENT, dependencies=[Depends(require_admin)],)
def delete_client(client_id: int, db: Session = Depends(get_db)):
    try:
        client_service.delete_client(db, client_id)
    except ValueError as error:
        raise HTTPException(status_code=404, detail=str(error))
