from typing import Dict, Any, Optional
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
import logging

from app.models.transaction import Transaction
from app.repositories.transaction_repository import transaction_repo
from app.services.account_service import account_service
from app.services.fraud_service import fraud_service
from app.services.audit_service import audit_service
from app.engines.fraud_engine import fraud_engine
from app.domain.enums import TransactionType, TransactionStatus, AccountStatus, ActionType, EntityType
from app.domain.exceptions import (
    AccountNotFoundException,
    AccountFrozenException,
    InsufficientFundsException,
    InvalidTransactionException,
    FraudDetectedException
)

logger = logging.getLogger(__name__)

class TransactionService:
    def process_transaction(
        self, 
        db: Session, 
        transaction_data: Dict[str, Any], 
        correlation_id: Optional[str] = None
    ) -> Transaction:
        # 1. Idempotency Check
        existing_tx = transaction_repo.get_by_reference(db, transaction_data["reference"])
        if existing_tx:
            logger.info(f"Idempotency hit for reference: {transaction_data['reference']}")
            return existing_tx
            
        # 2. Create Pending Transaction
        transaction_data["status"] = TransactionStatus.PENDING
        transaction = transaction_repo.create(db, obj_in=transaction_data)
        
        try:
            # 3. Validate Accounts & Balances
            self._validate_transaction(db, transaction)
            
            # 4. Fraud Detection
            fraud_result = fraud_engine.evaluate_transaction(db, transaction)
            if fraud_result.fraud_score > 0:
                customer_id = transaction.source_account.customer_id if transaction.source_account else None
                fraud_service.create_alert(
                    db=db,
                    transaction_id=transaction.id,
                    customer_id=customer_id,
                    fraud_score=fraud_result.fraud_score,
                    risk_level=fraud_result.risk_level.value,
                    triggered_rules=fraud_result.triggered_rules,
                    correlation_id=correlation_id
                )
            
            if fraud_result.is_fraudulent:
                transaction = transaction_repo.update(db, db_obj=transaction, obj_in={"status": TransactionStatus.FAILED, "failure_reason": "Blocked by Fraud Engine"})
                raise FraudDetectedException(f"Transaction blocked due to high fraud risk: {fraud_result.reasons}")

            # 5. Execute Double-Entry
            transaction = transaction_repo.update(db, db_obj=transaction, obj_in={"status": TransactionStatus.PROCESSING})
            self._execute_bookkeeping(db, transaction)
            
            # 6. Mark Completed
            transaction = transaction_repo.update(db, db_obj=transaction, obj_in={"status": TransactionStatus.COMPLETED})
            
            # 7. Audit
            audit_service.log_action(
                db=db,
                action=ActionType.TRANSACT,
                entity_type=EntityType.TRANSACTION,
                entity_id=transaction.id,
                correlation_id=correlation_id,
                after_state={"status": TransactionStatus.COMPLETED.value, "amount": transaction.amount, "type": transaction.transaction_type.value}
            )
            
            # DB session commit should be handled by caller (route or UoW)
            return transaction
            
        except Exception as e:
            # Rollback logic for transaction state (caller rolls back DB session)
            transaction.status = TransactionStatus.FAILED
            transaction.failure_reason = str(e)
            db.add(transaction)
            # We flush so the failed state is visible if caller decides to commit the failure
            db.flush()
            raise e

    def _validate_transaction(self, db: Session, transaction: Transaction):
        if transaction.amount <= 0:
            raise InvalidTransactionException("Amount must be greater than zero")
            
        if transaction.transaction_type in [TransactionType.WITHDRAWAL, TransactionType.TRANSFER]:
            source = account_service.get_account(db, transaction.source_account_id)
            if not source:
                raise AccountNotFoundException("Source account not found")
            if source.status != AccountStatus.ACTIVE:
                raise AccountFrozenException(f"Source account is {source.status.value}")
            if source.balance < transaction.amount:
                raise InsufficientFundsException("Insufficient funds in source account")
                
        if transaction.transaction_type in [TransactionType.DEPOSIT, TransactionType.TRANSFER]:
            dest = account_service.get_account(db, transaction.destination_account_id)
            if not dest:
                raise AccountNotFoundException("Destination account not found")
            if dest.status != AccountStatus.ACTIVE:
                raise AccountFrozenException(f"Destination account is {dest.status.value}")

    def _execute_bookkeeping(self, db: Session, transaction: Transaction):
        if transaction.transaction_type in [TransactionType.WITHDRAWAL, TransactionType.TRANSFER]:
            account_service.update_balance(db, transaction.source_account_id, -transaction.amount)
            
        if transaction.transaction_type in [TransactionType.DEPOSIT, TransactionType.TRANSFER]:
            account_service.update_balance(db, transaction.destination_account_id, transaction.amount)

    def get_transaction(self, db: Session, transaction_id: str) -> Optional[Transaction]:
        return transaction_repo.get(db, transaction_id)
        
    def list_transactions(self, db: Session, skip: int = 0, limit: int = 100) -> list[Transaction]:
        return transaction_repo.get_multi(db, skip=skip, limit=limit)

transaction_service = TransactionService()
