from sqlalchemy import Column, String, Integer, Float, Enum, ForeignKey
from sqlalchemy.orm import relationship
import uuid

from app.infrastructure.database.base_class import Base
from app.domain.enums import KYCStatus, CustomerRiskLevel

class Customer(Base):
    __tablename__ = "customers"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()), index=True)
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    phone = Column(String, nullable=True)
    national_id = Column(String, unique=True, index=True, nullable=False)
    
    kyc_status = Column(Enum(KYCStatus), default=KYCStatus.PENDING, nullable=False)
    risk_level = Column(Enum(CustomerRiskLevel), default=CustomerRiskLevel.MEDIUM, nullable=False)
    risk_score = Column(Float, default=0.0)
    
    accounts = relationship("Account", back_populates="customer", cascade="all, delete-orphan")
