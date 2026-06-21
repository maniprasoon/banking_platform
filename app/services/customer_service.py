from typing import List, Dict, Any, Optional
from sqlalchemy.orm import Session

from app.models.customer import Customer
from app.repositories.customer_repository import customer_repo
from app.services.audit_service import audit_service
from app.engines.risk_engine import risk_engine
from app.domain.enums import ActionType, EntityType, KYCStatus
from app.domain.exceptions import CustomerNotFoundException

class CustomerService:
    def create_customer(
        self, 
        db: Session, 
        customer_data: Dict[str, Any], 
        correlation_id: Optional[str] = None
    ) -> Customer:
        customer = customer_repo.create(db, obj_in=customer_data)
        
        audit_service.log_action(
            db=db,
            action=ActionType.CREATE,
            entity_type=EntityType.CUSTOMER,
            entity_id=customer.id,
            correlation_id=correlation_id,
            after_state={"id": customer.id, "email": customer.email, "status": customer.kyc_status}
        )
        return customer

    def update_kyc_status(
        self, 
        db: Session, 
        customer_id: str, 
        status: KYCStatus, 
        user_id: str,
        correlation_id: Optional[str] = None
    ) -> Customer:
        customer = customer_repo.get(db, customer_id)
        if not customer:
            raise CustomerNotFoundException(f"Customer {customer_id} not found")
            
        before_state = {"kyc_status": customer.kyc_status, "risk_level": customer.risk_level}
        
        customer = customer_repo.update(db, db_obj=customer, obj_in={"kyc_status": status})
        
        # Re-evaluate risk
        new_risk = risk_engine.evaluate_customer_risk(db, customer)
        if new_risk != customer.risk_level:
            customer = customer_repo.update(db, db_obj=customer, obj_in={"risk_level": new_risk})
            
        after_state = {"kyc_status": customer.kyc_status, "risk_level": customer.risk_level}
        
        audit_service.log_action(
            db=db,
            action=ActionType.UPDATE,
            entity_type=EntityType.CUSTOMER,
            entity_id=customer.id,
            user_id=user_id,
            correlation_id=correlation_id,
            before_state=before_state,
            after_state=after_state,
            details=f"KYC Status updated to {status.value}"
        )
        return customer

    def get_customer(self, db: Session, customer_id: str) -> Optional[Customer]:
        return customer_repo.get(db, customer_id)
        
    def list_customers(self, db: Session, skip: int = 0, limit: int = 100) -> List[Customer]:
        return customer_repo.get_multi(db, skip=skip, limit=limit)

customer_service = CustomerService()
