from pydantic import BaseModel
from typing import List
from app.domain.enums import CustomerRiskLevel

class FraudResult(BaseModel):
    is_fraudulent: bool
    fraud_score: float
    risk_level: CustomerRiskLevel
    triggered_rules: List[str]
    reasons: List[str]
