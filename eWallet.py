from errors import InsufficientFundsError, InvalidAmountError
from decorators import log_operation, require_unlocked

class EWallet:
    def __init__(self, owner):
        self.owner = owner
        self._balance = 0
        self.is_unlocked = False

    def unlock(self):
        self.is_unlocked = True

    def lock(self):
        self.is_unlocked = False

    def get_balance(self):
        return self._balance

    @log_operation
    def deposit(self, amount):
        if not isinstance(amount, (int, float)):
            raise InvalidAmountError("Error. Invalid amount")
        if amount <= 0:
            raise InvalidAmountError("Error. Invalid amount")
        self._balance += amount

    @require_unlocked
    @log_operation
    def withdraw(self, amount):
        if not isinstance(amount, (int, float)):
            raise InvalidAmountError("Error. Invalid amount")
        if amount <= 0:
            raise InvalidAmountError("Error. Invalid amount")
        if amount > self._balance:
            raise InsufficientFundsError("Error. Insufficient funds")
        self._balance -= amount