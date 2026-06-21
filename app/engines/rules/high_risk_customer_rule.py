from typing import Tuple
from sqlalchemy.orm import Session
from app.models.transaction import Transaction
from app.engines.rules.base_rule import FraudRule
from app.domain.enums import CustomerRiskLevel

class HighRiskCustomerRule(FraudRule):
    @property
    def name(self) -> str:
        return "HIGH_RISK_CUSTOMER_RULE"
        
    def evaluate(self, db: Session, transaction: Transaction) -> Tuple[bool, float, str]:
        if not transaction.source_account:
            return False, 0.0, ""
            
        customer = transaction.source_account.customer
        if not customer:
             return False, 0.0, ""
             
        if customer.risk_level in [CustomerRiskLevel.HIGH, CustomerRiskLevel.CRITICAL]:
            score = 40.0 if customer.risk_level == CustomerRiskLevel.HIGH else 70.0
            return True, score, f"Transaction from {customer.risk_level.value} risk customer"
            
        return False, 0.0, ""
