from typing import List
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.models.fraud import FraudAlert
from app.repositories.base_repository import BaseRepository

class FraudRepository(BaseRepository[FraudAlert]):
    def get_open_alerts(self, db: Session) -> List[FraudAlert]:
        stmt = select(FraudAlert).where(FraudAlert.resolution_status == "OPEN").order_by(FraudAlert.created_at.desc())
        return list(db.execute(stmt).scalars().all())

fraud_repo = FraudRepository(FraudAlert)
