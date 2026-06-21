from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.models.account import Account
from app.repositories.base_repository import BaseRepository

class AccountRepository(BaseRepository[Account]):
    def get_by_account_number(self, db: Session, account_number: str) -> Optional[Account]:
        stmt = select(Account).where(Account.account_number == account_number)
        return db.execute(stmt).scalars().first()

    def get_by_customer_id(self, db: Session, customer_id: str) -> List[Account]:
        stmt = select(Account).where(Account.customer_id == customer_id)
        return list(db.execute(stmt).scalars().all())

account_repo = AccountRepository(Account)
