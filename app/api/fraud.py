from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.api import deps
from app.schemas.fraud import FraudAlertResponse, FraudAlertResolve
from app.services.fraud_service import fraud_service
from app.repositories.fraud_repository import fraud_repo

router = APIRouter()

@router.get("/", response_model=List[FraudAlertResponse])
def get_open_alerts(db: Session = Depends(deps.get_db)):
    return fraud_repo.get_open_alerts(db)

@router.put("/{alert_id}/resolve", response_model=FraudAlertResponse)
def resolve_alert(
    alert_id: str,
    resolve_in: FraudAlertResolve,
    db: Session = Depends(deps.get_db),
    user_id: str = Depends(deps.get_user_id),
    correlation_id: str = Depends(deps.get_correlation_id)
):
    try:
        alert = fraud_service.resolve_alert(
            db, 
            alert_id, 
            resolve_in.status, 
            resolve_in.notes, 
            user_id, 
            correlation_id
        )
        db.commit()
        return alert
    except ValueError as e:
        db.rollback()
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))
