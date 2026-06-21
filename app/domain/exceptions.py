class BankingException(Exception):
    """Base exception for all banking domain errors"""
    pass

class InsufficientFundsException(BankingException):
    pass

class AccountFrozenException(BankingException):
    pass

class AccountNotFoundException(BankingException):
    pass

class CustomerNotFoundException(BankingException):
    pass

class InvalidTransactionException(BankingException):
    pass

class FraudDetectedException(BankingException):
    pass
