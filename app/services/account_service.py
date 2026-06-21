from typing import List, Dict, Any, Optional
from sqlalchemy.orm import Session

from app.models.account import Account
from app.repositories.account_repository import account_repo
from app.services.audit_service import audit_service
from app.domain.enums import ActionType, EntityType, AccountStatus
from app.domain.exceptions import AccountNotFoundException

class AccountService:
    def create_account(
        self, 
        db: Session, 
        account_data: Dict[str, Any], 
        correlation_id: Optional[str] = None
    ) -> Account:
        account = account_repo.create(db, obj_in=account_data)
        
        audit_service.log_action(
            db=db,
            action=ActionType.CREATE,
            entity_type=EntityType.ACCOUNT,
            entity_id=account.id,
            correlation_id=correlation_id,
            after_state={"id": account.id, "account_number": account.account_number, "type": account.account_type}
        )
        return account

    def update_balance(self, db: Session, account_id: str, amount_delta: float) -> Account:
        account = account_repo.get(db, account_id)
        if not account:
            raise AccountNotFoundException(f"Account {account_id} not found")
            
        new_balance = account.balance + amount_delta
        return account_repo.update(db, db_obj=account, obj_in={"balance": new_balance})

    def freeze_account(
        self, 
        db: Session, 
        account_id: str, 
        user_id: str,
        reason: str,
        correlation_id: Optional[str] = None
    ) -> Account:
        account = account_repo.get(db, account_id)
        if not account:
            raise AccountNotFoundException(f"Account {account_id} not found")
            
        before_state = {"status": account.status}
        account = account_repo.update(db, db_obj=account, obj_in={"status": AccountStatus.FROZEN})
        
        audit_service.log_action(
            db=db,
            action=ActionType.FREEZE,
            entity_type=EntityType.ACCOUNT,
            entity_id=account.id,
            user_id=user_id,
            correlation_id=correlation_id,
            before_state=before_state,
            after_state={"status": account.status},
            details=f"Account frozen. Reason: {reason}"
        )
        return account

    def get_account(self, db: Session, account_id: str) -> Optional[Account]:
        return account_repo.get(db, account_id)
        
    def list_accounts(self, db: Session, skip: int = 0, limit: int = 100) -> List[Account]:
        return account_repo.get_multi(db, skip=skip, limit=limit)

account_service = AccountService()
