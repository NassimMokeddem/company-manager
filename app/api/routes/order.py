from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.order import (
    OrderCreate, 
    OrderUpdate, 
    OrderResponse
)
from app.services import order_service
from app.dependencies import get_current_user, require_admin


router = APIRouter(
    prefix="/orders",
    tags=["Orders"],
    dependencies=[Depends(get_current_user)],
)


@router.post(
    "/",
    response_model=OrderResponse,
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(require_admin)],
)
def create_order(
    order_data: OrderCreate,
    db: Session = Depends(get_db),
):
    try:
        return order_service.create_order(db, order_data)
    except ValueError as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.get("/", response_model=list[OrderResponse])
def get_orders(db: Session = Depends(get_db)):
    return order_service.get_orders(db)


@router.get("/client/{client_id}", response_model=list[OrderResponse])
def get_orders_by_client(
    client_id: int,
    db: Session = Depends(get_db),
):
    try:
        return order_service.get_orders_by_client(db, client_id)
    except ValueError as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.get("/{order_id}", response_model=OrderResponse)
def get_order(
    order_id: int,
    db: Session = Depends(get_db),
):
    try:
        return order_service.get_order(db, order_id)
    except ValueError as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.patch(
    "/{order_id}",
    response_model=OrderResponse,
    dependencies=[Depends(require_admin)],
)
def update_order(
    order_id: int,
    order_data: OrderUpdate,
    db: Session = Depends(get_db),
):
    try:
        return order_service.update_order(db, order_id, order_data)
    except ValueError as error:
        raise HTTPException(status_code=404, detail=str(error))


@router.delete(
    "/{order_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    dependencies=[Depends(require_admin)],
)
def delete_order(
    order_id: int,
    db: Session = Depends(get_db),
):
    try:
        order_service.delete_order(db, order_id)
    except ValueError as error:
        raise HTTPException(status_code=404, detail=str(error))
