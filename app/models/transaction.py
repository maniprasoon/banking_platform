from sqlalchemy import Column, String, Float, Enum, ForeignKey
from sqlalchemy.orm import relationship
import uuid

from app.infrastructure.database.base_class import Base
from app.domain.enums import TransactionType, TransactionStatus

class Transaction(Base):
    __tablename__ = "transactions"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()), index=True)
    reference = Column(String, unique=True, index=True, nullable=False) # Idempotency key / ref
    
    transaction_type = Column(Enum(TransactionType), nullable=False)
    status = Column(Enum(TransactionStatus), default=TransactionStatus.PENDING, nullable=False)
    
    amount = Column(Float, nullable=False)
    currency = Column(String, default="USD", nullable=False)
    
    # Optional source/destination depending on DEPOSIT/WITHDRAWAL/TRANSFER
    source_account_id = Column(String, ForeignKey("accounts.id"), nullable=True)
    destination_account_id = Column(String, ForeignKey("accounts.id"), nullable=True)
    
    description = Column(String, nullable=True)
    failure_reason = Column(String, nullable=True)
    
    source_account = relationship("Account", foreign_keys=[source_account_id], back_populates="source_transactions")
    destination_account = relationship("Account", foreign_keys=[destination_account_id], back_populates="destination_transactions")
