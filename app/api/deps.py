from typing import Generator, Optional
from fastapi import Header
from app.infrastructure.database.session import SessionLocal

def get_db() -> Generator:
    try:
        db = SessionLocal()
        yield db
    finally:
        db.close()

def get_correlation_id(x_correlation_id: Optional[str] = Header(None)) -> Optional[str]:
    return x_correlation_id

def get_user_id(x_user_id: Optional[str] = Header("system")) -> str:
    return x_user_id
