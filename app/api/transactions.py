from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.api import deps
from app.schemas.transaction import TransactionCreate, TransactionResponse
from app.services.transaction_service import transaction_service
from app.domain.exceptions import BankingException

router = APIRouter()

@router.post("/", response_model=TransactionResponse, status_code=status.HTTP_201_CREATED)
def create_transaction(
    tx_in: TransactionCreate,
    db: Session = Depends(deps.get_db),
    correlation_id: str = Depends(deps.get_correlation_id)
):
    try:
        transaction = transaction_service.process_transaction(db, tx_in.model_dump(), correlation_id)
        db.commit()
        return transaction
    except BankingException as e:
        db.commit() # Commit the failed state
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail="Internal Server Error")

@router.get("/{transaction_id}", response_model=TransactionResponse)
def get_transaction(transaction_id: str, db: Session = Depends(deps.get_db)):
    transaction = transaction_service.get_transaction(db, transaction_id)
    if not transaction:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return transaction

@router.get("/", response_model=List[TransactionResponse])
def list_transactions(skip: int = 0, limit: int = 100, db: Session = Depends(deps.get_db)):
    return transaction_service.list_transactions(db, skip=skip, limit=limit)
