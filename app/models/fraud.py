from sqlalchemy import Column, String, Float, Enum, JSON, ForeignKey
from sqlalchemy.orm import relationship
import uuid

from app.infrastructure.database.base_class import Base
from app.domain.enums import CustomerRiskLevel # Reusing risk levels for alert severity

class FraudAlert(Base):
    __tablename__ = "fraud_alerts"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()), index=True)
    transaction_id = Column(String, ForeignKey("transactions.id"), nullable=True)
    customer_id = Column(String, ForeignKey("customers.id"), nullable=True)
    
    fraud_score = Column(Float, nullable=False)
    risk_level = Column(Enum(CustomerRiskLevel), nullable=False) # LOW, MEDIUM, HIGH, CRITICAL
    
    triggered_rules = Column(JSON, nullable=False) # List of rule names triggered
    resolution_status = Column(String, default="OPEN") # OPEN, INVESTIGATING, RESOLVED_FALSE_POSITIVE, RESOLVED_TRUE_POSITIVE
    resolution_notes = Column(String, nullable=True)
    
    transaction = relationship("Transaction", backref="fraud_alerts")
    customer = relationship("Customer", backref="fraud_alerts")
