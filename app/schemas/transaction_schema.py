from datetime import datetime
from decimal import Decimal
from typing import Literal
from uuid import UUID

from pydantic import BaseModel


class TransactionCreate(BaseModel):
    method: Literal["pix"] = "pix"


class TransactionResponse(BaseModel):
    id: UUID
    order_id: UUID
    amount: Decimal
    currency: str
    status: str
    provider: str
    external_id: str | None
    method: str
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}