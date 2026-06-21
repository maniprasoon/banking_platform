from typing import Optional, Dict, Any
from sqlalchemy.orm import Session

from app.models.audit import AuditLog
from app.repositories.audit_repository import audit_repo
from app.domain.enums import ActionType, EntityType

class AuditService:
    def log_action(
        self,
        db: Session,
        action: ActionType,
        entity_type: EntityType,
        entity_id: str,
        user_id: Optional[str] = None,
        correlation_id: Optional[str] = None,
        before_state: Optional[Dict[str, Any]] = None,
        after_state: Optional[Dict[str, Any]] = None,
        details: Optional[str] = None
    ) -> AuditLog:
        obj_in = {
            "action": action,
            "entity_type": entity_type,
            "entity_id": entity_id,
            "user_id": user_id,
            "correlation_id": correlation_id,
            "before_state": before_state,
            "after_state": after_state,
            "details": details
        }
        return audit_repo.create(db, obj_in=obj_in)

audit_service = AuditService()
