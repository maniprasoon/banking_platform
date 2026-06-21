from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from app.domain.enums import CustomerRiskLevel

class FraudAlertResponse(BaseModel):
    id: str
    transaction_id: Optional[str] = None
    customer_id: Optional[str] = None
    fraud_score: float
    risk_level: CustomerRiskLevel
    triggered_rules: List[str]
    resolution_status: str
    resolution_notes: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True

class FraudAlertResolve(BaseModel):
    status: str
    notes: str
