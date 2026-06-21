from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.api import deps
from app.schemas.account import AccountCreate, AccountResponse, AccountFreeze
from app.services.account_service import account_service
from app.domain.exceptions import AccountNotFoundException

router = APIRouter()

@router.post("/", response_model=AccountResponse, status_code=status.HTTP_201_CREATED)
def create_account(
    account_in: AccountCreate,
    db: Session = Depends(deps.get_db),
    correlation_id: str = Depends(deps.get_correlation_id)
):
    try:
        account = account_service.create_account(db, account_in.model_dump(), correlation_id)
        db.commit()
        return account
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/{account_id}", response_model=AccountResponse)
def get_account(account_id: str, db: Session = Depends(deps.get_db)):
    account = account_service.get_account(db, account_id)
    if not account:
        raise HTTPException(status_code=404, detail="Account not found")
    return account

@router.get("/", response_model=List[AccountResponse])
def list_accounts(skip: int = 0, limit: int = 100, db: Session = Depends(deps.get_db)):
    return account_service.list_accounts(db, skip=skip, limit=limit)

@router.post("/{account_id}/freeze", response_model=AccountResponse)
def freeze_account(
    account_id: str,
    freeze_in: AccountFreeze,
    db: Session = Depends(deps.get_db),
    user_id: str = Depends(deps.get_user_id),
    correlation_id: str = Depends(deps.get_correlation_id)
):
    try:
        account = account_service.freeze_account(db, account_id, user_id, freeze_in.reason, correlation_id)
        db.commit()
        return account
    except AccountNotFoundException as e:
        db.rollback()
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))
