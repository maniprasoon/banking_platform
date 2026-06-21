from sqlalchemy import Column, String, Enum, Text, JSON
import uuid

from app.infrastructure.database.base_class import Base
from app.domain.enums import ActionType, EntityType

class AuditLog(Base):
    __tablename__ = "audit_logs"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()), index=True)
    correlation_id = Column(String, index=True, nullable=True) # To trace requests
    
    action = Column(Enum(ActionType), nullable=False)
    entity_type = Column(Enum(EntityType), nullable=False)
    entity_id = Column(String, index=True, nullable=False)
    
    user_id = Column(String, nullable=True) # ID of staff member performing action
    
    # Store state before and after as JSON
    before_state = Column(JSON, nullable=True)
    after_state = Column(JSON, nullable=True)
    
    details = Column(Text, nullable=True)
