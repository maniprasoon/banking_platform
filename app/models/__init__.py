from .customer import Customer
from .account import Account
from .transaction import Transaction
from .audit import AuditLog
from .fraud import FraudAlert

# This file is used to import all models so Alembic can find them automatically
__all__ = [
    "Customer",
    "Account",
    "Transaction",
    "AuditLog",
    "FraudAlert"
]
