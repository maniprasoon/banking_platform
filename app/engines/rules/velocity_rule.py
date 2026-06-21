from typing import Tuple
from sqlalchemy.orm import Session
from app.models.transaction import Transaction
from app.engines.rules.base_rule import FraudRule
from app.repositories.transaction_repository import transaction_repo
from app.config.settings import settings

class VelocityRule(FraudRule):
    @property
    def name(self) -> str:
        return "VELOCITY_RULE"
        
    def evaluate(self, db: Session, transaction: Transaction) -> Tuple[bool, float, str]:
        if not transaction.source_account_id:
            return False, 0.0, ""
            
        timeframe = settings.FRAUD_VELOCITY_TIMEFRAME_MINUTES
        max_tx = settings.FRAUD_VELOCITY_MAX_TRANSACTIONS
        
        count = transaction_repo.get_count_in_timeframe(db, transaction.source_account_id, timeframe)
        
        if count >= max_tx:
            return True, 50.0, f"Account had {count} transactions in the last {timeframe} minutes (max: {max_tx})"
            
        return False, 0.0, ""
