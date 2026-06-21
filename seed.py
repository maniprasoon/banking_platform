import httpx
import uuid
from sqlalchemy.orm import Session
from app.infrastructure.database.base_class import Base
from app.infrastructure.database.session import SessionLocal, engine
from app.models.customer import Customer
from app.models.account import Account
from app.domain.enums import KYCStatus, CustomerRiskLevel, AccountType, AccountStatus

def seed_db():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        # Check if already seeded
        if db.query(Customer).count() > 0:
            print("Database already seeded")
            return

        print("Seeding database...")
        
        # 1. Customers
        c1 = Customer(
            first_name="Alice", last_name="Smith", email="alice@example.com", 
            phone="555-0100", national_id="NID100", kyc_status=KYCStatus.APPROVED, 
            risk_level=CustomerRiskLevel.LOW
        )
        c2 = Customer(
            first_name="Bob", last_name="Jones", email="bob@example.com", 
            phone="555-0200", national_id="NID200", kyc_status=KYCStatus.PENDING, 
            risk_level=CustomerRiskLevel.MEDIUM
        )
        c3 = Customer(
            first_name="Charlie", last_name="Brown", email="charlie@example.com", 
            phone="555-0300", national_id="NID300", kyc_status=KYCStatus.APPROVED, 
            risk_level=CustomerRiskLevel.HIGH
        )
        
        db.add_all([c1, c2, c3])
        db.flush()

        # 2. Accounts
        a1 = Account(
            account_number="ACC100", customer_id=c1.id, account_type=AccountType.SAVINGS, 
            status=AccountStatus.ACTIVE, balance=5000.00
        )
        a2 = Account(
            account_number="ACC101", customer_id=c1.id, account_type=AccountType.CURRENT, 
            status=AccountStatus.ACTIVE, balance=1500.00
        )
        a3 = Account(
            account_number="ACC200", customer_id=c2.id, account_type=AccountType.SAVINGS, 
            status=AccountStatus.ACTIVE, balance=100.00
        )
        a4 = Account(
            account_number="ACC300", customer_id=c3.id, account_type=AccountType.CURRENT, 
            status=AccountStatus.ACTIVE, balance=25000.00
        )
        
        db.add_all([a1, a2, a3, a4])
        db.commit()
        
        print("Seeding completed successfully.")

    except Exception as e:
        print(f"Error seeding DB: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    seed_db()
