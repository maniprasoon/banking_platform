from typing import List
from sqlalchemy.orm import Session
from app.models.transaction import Transaction
from app.engines.rules.base_rule import FraudRule
from app.engines.rules.velocity_rule import VelocityRule
from app.engines.rules.large_amount_rule import LargeAmountRule
from app.engines.rules.high_risk_customer_rule import HighRiskCustomerRule
from app.engines.rules.dormant_account_rule import DormantAccountRule
from app.engines.schemas import FraudResult
from app.domain.enums import CustomerRiskLevel

class FraudEngine:
    def __init__(self):
        self.rules: List[FraudRule] = [
            VelocityRule(),
            LargeAmountRule(),
            HighRiskCustomerRule(),
            DormantAccountRule()
        ]
        
    def evaluate_transaction(self, db: Session, transaction: Transaction) -> FraudResult:
        total_score = 0.0
        triggered_rules = []
        reasons = []
        
        for rule in self.rules:
            triggered, score, reason = rule.evaluate(db, transaction)
            if triggered:
                total_score += score
                triggered_rules.append(rule.name)
                reasons.append(reason)
                
        # Cap score at 100
        total_score = min(total_score, 100.0)
        
        # Determine risk level
        if total_score >= 80:
            risk_level = CustomerRiskLevel.CRITICAL
            is_fraudulent = True
        elif total_score >= 50:
            risk_level = CustomerRiskLevel.HIGH
            is_fraudulent = True # We might just block these or flag for review
        elif total_score >= 20:
            risk_level = CustomerRiskLevel.MEDIUM
            is_fraudulent = False
        else:
            risk_level = CustomerRiskLevel.LOW
            is_fraudulent = False
            
        return FraudResult(
            is_fraudulent=is_fraudulent,
            fraud_score=total_score,
            risk_level=risk_level,
            triggered_rules=triggered_rules,
            reasons=reasons
        )

fraud_engine = FraudEngine()
