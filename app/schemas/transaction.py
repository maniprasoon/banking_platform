from pydantic import BaseModel
from typing import Optional
from app.domain.enums import TransactionType, TransactionStatus

class TransactionBase(BaseModel):
    reference: str
    transaction_type: TransactionType
    amount: float
    currency: str = "USD"
    source_account_id: Optional[str] = None
    destination_account_id: Optional[str] = None
    description: Optional[str] = None

class TransactionCreate(TransactionBase):
    pass

class TransactionResponse(TransactionBase):
    id: str
    status: TransactionStatus
    failure_reason: Optional[str] = None

    class Config:
        from_attributes = True
