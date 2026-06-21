from typing import Optional
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.models.customer import Customer
from app.repositories.base_repository import BaseRepository

class CustomerRepository(BaseRepository[Customer]):
    def get_by_email(self, db: Session, email: str) -> Optional[Customer]:
        stmt = select(Customer).where(Customer.email == email)
        return db.execute(stmt).scalars().first()

    def get_by_national_id(self, db: Session, national_id: str) -> Optional[Customer]:
        stmt = select(Customer).where(Customer.national_id == national_id)
        return db.execute(stmt).scalars().first()

customer_repo = CustomerRepository(Customer)
