from sqlalchemy import Column, String, Float, Enum, ForeignKey
from sqlalchemy.orm import relationship
import uuid

from app.infrastructure.database.base_class import Base
from app.domain.enums import AccountType, AccountStatus

class Account(Base):
    __tablename__ = "accounts"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()), index=True)
    account_number = Column(String, unique=True, index=True, nullable=False)
    customer_id = Column(String, ForeignKey("customers.id"), nullable=False)
    
    account_type = Column(Enum(AccountType), nullable=False)
    status = Column(Enum(AccountStatus), default=AccountStatus.ACTIVE, nullable=False)
    
    balance = Column(Float, default=0.0, nullable=False)
    currency = Column(String, default="USD", nullable=False)
    
    customer = relationship("Customer", back_populates="accounts")
    
    # Transactions where this account is the source
    source_transactions = relationship("Transaction", foreign_keys="[Transaction.source_account_id]", back_populates="source_account")
    # Transactions where this account is the destination
    destination_transactions = relationship("Transaction", foreign_keys="[Transaction.destination_account_id]", back_populates="destination_account")
