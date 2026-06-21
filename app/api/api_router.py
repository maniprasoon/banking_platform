from fastapi import APIRouter

from app.api import customers, accounts, transactions, fraud, audit

api_router = APIRouter()
api_router.include_router(customers.router, prefix="/customers", tags=["customers"])
api_router.include_router(accounts.router, prefix="/accounts", tags=["accounts"])
api_router.include_router(transactions.router, prefix="/transactions", tags=["transactions"])
api_router.include_router(fraud.router, prefix="/fraud", tags=["fraud"])
api_router.include_router(audit.router, prefix="/audit", tags=["audit"])
