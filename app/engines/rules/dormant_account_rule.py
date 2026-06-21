from typing import Tuple
from sqlalchemy.orm import Session
from datetime import datetime, timezone, timedelta
from app.models.transaction import Transaction
from app.engines.rules.base_rule import FraudRule
from app.repositories.transaction_repository import transaction_repo
from app.config.settings import settings

class DormantAccountRule(FraudRule):
    @property
    def name(self) -> str:
        return "DORMANT_ACCOUNT_RULE"
        
    def evaluate(self, db: Session, transaction: Transaction) -> Tuple[bool, float, str]:
        if not transaction.source_account_id:
            return False, 0.0, ""
            
        dormant_days = settings.FRAUD_DORMANT_DAYS
        
        # Get most recent transaction before this one
        recent_txs = transaction_repo.get_recent_by_account(db, transaction.source_account_id, limit=2)
        # If this is the only transaction, or no previous transactions, it's not "dormant then active" in a bad way
        if len(recent_txs) < 2:
             return False, 0.0, ""
             
        # The 0th is the current one (if saved) or the most recent past one.
        # Let's assume the current transaction isn't committed yet when evaluated.
        last_tx = recent_txs[0] 
        
        # Check time difference
        if last_tx.created_at:
             # Ensure last_tx.created_at is timezone-aware
            last_tx_time = last_tx.created_at
            if last_tx_time.tzinfo is None:
                last_tx_time = last_tx_time.replace(tzinfo=timezone.utc)
            
            days_since_last_tx = (datetime.now(timezone.utc) - last_tx_time).days
            if days_since_last_tx >= dormant_days:
                return True, 60.0, f"Account was dormant for {days_since_last_tx} days before this transaction"
                
        return False, 0.0, ""
