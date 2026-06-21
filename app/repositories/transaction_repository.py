from typing import Optional, List
from sqlalchemy.orm import Session
from sqlalchemy import select, and_
from datetime import datetime, timedelta

from app.models.transaction import Transaction
from app.repositories.base_repository import BaseRepository

class TransactionRepository(BaseRepository[Transaction]):
    def get_by_reference(self, db: Session, reference: str) -> Optional[Transaction]:
        stmt = select(Transaction).where(Transaction.reference == reference)
        return db.execute(stmt).scalars().first()
        
    def get_recent_by_account(self, db: Session, account_id: str, limit: int = 10) -> List[Transaction]:
        stmt = select(Transaction).where(
            (Transaction.source_account_id == account_id) | 
            (Transaction.destination_account_id == account_id)
        ).order_by(Transaction.created_at.desc()).limit(limit)
        return list(db.execute(stmt).scalars().all())

    def get_count_in_timeframe(self, db: Session, account_id: str, minutes: int) -> int:
        time_threshold = datetime.utcnow() - timedelta(minutes=minutes)
        stmt = select(Transaction).where(
            and_(
                Transaction.source_account_id == account_id,
                Transaction.created_at >= time_threshold
            )
        )
        return len(list(db.execute(stmt).scalars().all()))

transaction_repo = TransactionRepository(Transaction)
