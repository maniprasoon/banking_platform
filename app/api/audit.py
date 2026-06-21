from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from app.api import deps
from app.schemas.audit import AuditLogResponse
from app.repositories.audit_repository import audit_repo

router = APIRouter()

@router.get("/", response_model=List[AuditLogResponse])
def get_audit_logs(skip: int = 0, limit: int = 100, db: Session = Depends(deps.get_db)):
    return audit_repo.get_multi(db, skip=skip, limit=limit)

@router.get("/entity/{entity_type}/{entity_id}", response_model=List[AuditLogResponse])
def get_entity_logs(entity_type: str, entity_id: str, db: Session = Depends(deps.get_db)):
    return audit_repo.get_by_entity(db, entity_type, entity_id)
