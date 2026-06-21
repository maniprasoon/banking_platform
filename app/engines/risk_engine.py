from sqlalchemy.orm import Session
from app.models.customer import Customer
from app.domain.enums import CustomerRiskLevel

class RiskEngine:
    def evaluate_customer_risk(self, db: Session, customer: Customer) -> CustomerRiskLevel:
        # Simplified risk evaluation based on KYC and account count (for demo purposes)
        if customer.kyc_status == "REJECTED":
            return CustomerRiskLevel.CRITICAL
            
        score = customer.risk_score
        
        if score > 80:
            return CustomerRiskLevel.CRITICAL
        elif score > 50:
            return CustomerRiskLevel.HIGH
        elif score > 20:
            return CustomerRiskLevel.MEDIUM
        return CustomerRiskLevel.LOW

risk_engine = RiskEngine()
