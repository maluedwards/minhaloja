from decimal import Decimal
from uuid import UUID
from datetime import datetime

from pydantic import BaseModel, EmailStr, Field


class OrderCreate(BaseModel):
    customer_name: str = Field(min_length=2, max_length=100)
    customer_email: EmailStr
    total_amount: Decimal = Field(gt=0, max_digits=10, decimal_places=2)


class OrderResponse(BaseModel):
    id: UUID
    customer_name: str
    customer_email: EmailStr
    total_amount: Decimal
    status: str
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}