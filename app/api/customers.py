from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.api import deps
from app.schemas.customer import CustomerCreate, CustomerResponse, CustomerUpdateKYC
from app.services.customer_service import customer_service
from app.domain.exceptions import CustomerNotFoundException

router = APIRouter()

@router.post("/", response_model=CustomerResponse, status_code=status.HTTP_201_CREATED)
def create_customer(
    customer_in: CustomerCreate,
    db: Session = Depends(deps.get_db),
    correlation_id: str = Depends(deps.get_correlation_id)
):
    try:
        customer = customer_service.create_customer(db, customer_in.model_dump(), correlation_id)
        db.commit()
        return customer
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/{customer_id}", response_model=CustomerResponse)
def get_customer(customer_id: str, db: Session = Depends(deps.get_db)):
    customer = customer_service.get_customer(db, customer_id)
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")
    return customer

@router.get("/", response_model=List[CustomerResponse])
def list_customers(skip: int = 0, limit: int = 100, db: Session = Depends(deps.get_db)):
    return customer_service.list_customers(db, skip=skip, limit=limit)

@router.put("/{customer_id}/kyc", response_model=CustomerResponse)
def update_kyc(
    customer_id: str,
    kyc_in: CustomerUpdateKYC,
    db: Session = Depends(deps.get_db),
    user_id: str = Depends(deps.get_user_id),
    correlation_id: str = Depends(deps.get_correlation_id)
):
    try:
        customer = customer_service.update_kyc_status(db, customer_id, kyc_in.status, user_id, correlation_id)
        db.commit()
        return customer
    except CustomerNotFoundException as e:
        db.rollback()
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))
