from typing import Tuple
from sqlalchemy.orm import Session
from app.models.transaction import Transaction
from app.engines.rules.base_rule import FraudRule
from app.config.settings import settings

class LargeAmountRule(FraudRule):
    @property
    def name(self) -> str:
        return "LARGE_AMOUNT_RULE"
        
    def evaluate(self, db: Session, transaction: Transaction) -> Tuple[bool, float, str]:
        threshold = settings.FRAUD_LARGE_AMOUNT_THRESHOLD
        
        if transaction.amount >= threshold:
            return True, 30.0, f"Transaction amount {transaction.amount} exceeds threshold {threshold}"
            
        return False, 0.0, ""
