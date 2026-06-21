import pytest
from unittest.mock import MagicMock
from app.engines.rules.large_amount_rule import LargeAmountRule
from app.models.transaction import Transaction
from app.domain.enums import TransactionType

def test_large_amount_rule_triggers():
    rule = LargeAmountRule()
    
    # Mock transaction above threshold
    tx = Transaction(amount=15000.0, transaction_type=TransactionType.TRANSFER)
    db = MagicMock()
    
    triggered, score, reason = rule.evaluate(db, tx)
    
    assert triggered is True
    assert score == 30.0
    assert "exceeds threshold" in reason

def test_large_amount_rule_passes():
    rule = LargeAmountRule()
    
    # Mock transaction below threshold
    tx = Transaction(amount=5000.0, transaction_type=TransactionType.TRANSFER)
    db = MagicMock()
    
    triggered, score, reason = rule.evaluate(db, tx)
    
    assert triggered is False
    assert score == 0.0
