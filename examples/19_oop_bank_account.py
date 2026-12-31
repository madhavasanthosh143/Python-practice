"""Encapsulate account state and enforce a withdrawal invariant.

Expected output: balance: 70
"""


class BankAccount:
    def __init__(self, opening_balance: int) -> None:
        if opening_balance < 0:
            raise ValueError("opening balance cannot be negative")
        self._balance = opening_balance

    @property
    def balance(self) -> int:
        return self._balance

    def deposit(self, amount: int) -> None:
        if amount <= 0:
            raise ValueError("deposit must be positive")
        self._balance += amount

    def withdraw(self, amount: int) -> None:
        if amount <= 0 or amount > self._balance:
            raise ValueError("withdrawal must be positive and within balance")
        self._balance -= amount


if __name__ == "__main__":
    account = BankAccount(100)
    account.deposit(20)
    account.withdraw(50)
    print(f"balance: {account.balance}")
