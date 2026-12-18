from decimal import Decimal
from pydantic import BaseModel, ConfigDict, Field


class OrderCreate(BaseModel):
    amount: Decimal = Field(
        gt=0,
        max_digits=10,
        decimal_places=2,
    )
    client_id: int = Field(gt=0)


class OrderUpdate(BaseModel):
    amount: Decimal | None = Field(
        default=None,
        gt=0,
        max_digits=10,
        decimal_places=2,
    )


class OrderResponse(BaseModel):
    id: int
    amount: Decimal
    client_id: int

    model_config = ConfigDict(from_attributes=True)
