from pydantic import BaseModel, EmailStr
from typing import Optional
from app.domain.enums import KYCStatus, CustomerRiskLevel

class CustomerBase(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    phone: Optional[str] = None
    national_id: str

class CustomerCreate(CustomerBase):
    pass

class CustomerUpdateKYC(BaseModel):
    status: KYCStatus

class CustomerResponse(CustomerBase):
    id: str
    kyc_status: KYCStatus
    risk_level: CustomerRiskLevel
    risk_score: float

    class Config:
        from_attributes = True
