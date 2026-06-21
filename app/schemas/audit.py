from pydantic import BaseModel
from typing import Optional, Any, Dict
from datetime import datetime
from app.domain.enums import ActionType, EntityType

class AuditLogResponse(BaseModel):
    id: str
    correlation_id: Optional[str] = None
    action: ActionType
    entity_type: EntityType
    entity_id: str
    user_id: Optional[str] = None
    before_state: Optional[Dict[str, Any]] = None
    after_state: Optional[Dict[str, Any]] = None
    details: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True
