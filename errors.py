class TransactionError(Exception):
    pass

class InsufficientFundsError(TransactionError):
    pass

class InvalidAmountError(TransactionError):
    pass

class AuthError(Exception):
    pass