from typing import List, Dict, Any, Optional
from sqlalchemy.orm import Session

from app.models.fraud import FraudAlert
from app.repositories.fraud_repository import fraud_repo
from app.services.audit_service import audit_service
from app.domain.enums import ActionType, EntityType

class FraudService:
    def create_alert(
        self,
        db: Session,
        transaction_id: str,
        customer_id: Optional[str],
        fraud_score: float,
        risk_level: str,
        triggered_rules: List[str],
        correlation_id: Optional[str] = None
    ) -> FraudAlert:
        obj_in = {
            "transaction_id": transaction_id,
            "customer_id": customer_id,
            "fraud_score": fraud_score,
            "risk_level": risk_level,
            "triggered_rules": triggered_rules,
            "resolution_status": "OPEN"
        }
        
        alert = fraud_repo.create(db, obj_in=obj_in)
        
        audit_service.log_action(
            db=db,
            action=ActionType.FLAG_FRAUD,
            entity_type=EntityType.TRANSACTION,
            entity_id=transaction_id,
            correlation_id=correlation_id,
            after_state={"alert_id": alert.id, "score": fraud_score, "rules": triggered_rules},
            details=f"Fraud alert generated with score {fraud_score}"
        )
        
        return alert

    def resolve_alert(
        self, 
        db: Session, 
        alert_id: str, 
        status: str, 
        notes: str,
        user_id: str,
        correlation_id: Optional[str] = None
    ) -> FraudAlert:
        alert = fraud_repo.get(db, alert_id)
        if not alert:
            raise ValueError("Alert not found")
            
        before_state = {"status": alert.resolution_status}
        
        alert = fraud_repo.update(db, db_obj=alert, obj_in={"resolution_status": status, "resolution_notes": notes})
        
        audit_service.log_action(
            db=db,
            action=ActionType.UPDATE,
            entity_type=EntityType.SYSTEM,
            entity_id=alert.id,
            user_id=user_id,
            correlation_id=correlation_id,
            before_state=before_state,
            after_state={"status": status, "notes": notes},
            details=f"Fraud alert resolved with status {status}"
        )
        
        return alert

fraud_service = FraudService()
