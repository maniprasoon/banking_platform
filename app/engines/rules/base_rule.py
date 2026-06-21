from abc import ABC, abstractmethod
from typing import Dict, Any, Tuple
from sqlalchemy.orm import Session
from app.models.transaction import Transaction

class FraudRule(ABC):
    @property
    @abstractmethod
    def name(self) -> str:
        pass
        
    @abstractmethod
    def evaluate(self, db: Session, transaction: Transaction) -> Tuple[bool, float, str]:
        """
        Evaluates the rule against a transaction.
        Returns:
            Tuple[bool, float, str]: (Rule triggered, Risk score added if triggered, Reason)
        """
        pass
