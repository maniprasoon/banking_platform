from typing import List
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.models.audit import AuditLog
from app.repositories.base_repository import BaseRepository

class AuditRepository(BaseRepository[AuditLog]):
    def get_by_entity(self, db: Session, entity_type: str, entity_id: str) -> List[AuditLog]:
        stmt = select(AuditLog).where(
            AuditLog.entity_type == entity_type,
            AuditLog.entity_id == entity_id
        ).order_by(AuditLog.created_at.desc())
        return list(db.execute(stmt).scalars().all())
        
    def get_by_correlation_id(self, db: Session, correlation_id: str) -> List[AuditLog]:
        stmt = select(AuditLog).where(
            AuditLog.correlation_id == correlation_id
        ).order_by(AuditLog.created_at.asc())
        return list(db.execute(stmt).scalars().all())

audit_repo = AuditRepository(AuditLog)
