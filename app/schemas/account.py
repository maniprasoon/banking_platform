from pydantic import BaseModel
from typing import Optional
from app.domain.enums import AccountType, AccountStatus

class AccountBase(BaseModel):
    account_number: str
    customer_id: str
    account_type: AccountType
    currency: str = "USD"

class AccountCreate(AccountBase):
    pass

class AccountFreeze(BaseModel):
    reason: str

class AccountResponse(AccountBase):
    id: str
    status: AccountStatus
    balance: float

    class Config:
        from_attributes = True
