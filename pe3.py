"""Pair Exercise #3: Functions and Classes."""
import datetime
import string  # test_pe3.py uses `string` via `from pe3 import *`


# ---------------------------------------------------------------------------
# Functions: Caesar cipher
# ---------------------------------------------------------------------------
def encode(input_text, shift):
    """Shift each letter forward by `shift`; return (alphabet list, encoded text).

    Output letters are lowercase; non-letters (spaces, punctuation, digits) are unchanged.
    """
    alphabet = list(string.ascii_lowercase)
    encoded = []
    for char in input_text.lower():
        if char in alphabet:
            encoded.append(alphabet[(alphabet.index(char) + shift) % 26])
        else:
            encoded.append(char)
    return alphabet, ''.join(encoded)


def decode(input_text, shift):
    """Reverse encode(): shift each letter back by `shift` and return the text."""
    return encode(input_text, -shift)[1]


# ---------------------------------------------------------------------------
# Classes: bank accounts
# ---------------------------------------------------------------------------
class BankAccount:
    def __init__(self, name="Rainy", ID="1234", creation_date=None, balance=0):
        if creation_date is None:
            creation_date = datetime.date.today()
        if not isinstance(creation_date, datetime.date):
            raise Exception("creation_date must be a datetime.date")
        if creation_date > datetime.date.today():
            raise Exception("creation_date cannot be in the future")
        self.name = name
        self.ID = ID
        self.creation_date = creation_date
        self.balance = balance

    def deposit(self, amount):
        if amount < 0:
            print("Deposit amount cannot be negative.")
        else:
            self.balance += amount
        self.view_balance()

    def withdraw(self, amount):
        self.balance -= amount
        self.view_balance()

    def view_balance(self):
        print(f"Balance: ${self.balance}")
        return self.balance


class SavingsAccount(BankAccount):
    def withdraw(self, amount):
        age_in_days = (datetime.date.today() - self.creation_date).days
        if age_in_days < 180:
            print("Withdrawals are only permitted after the account is 180 days old.")
        elif amount > self.balance:
            print("Overdrafts are not permitted on a savings account.")
        else:
            self.balance -= amount
        self.view_balance()


class CheckingAccount(BankAccount):
    OVERDRAFT_FEE = 30

    def withdraw(self, amount):
        self.balance -= amount
        if self.balance < 0:
            self.balance -= self.OVERDRAFT_FEE
            print(f"Overdraft: ${self.OVERDRAFT_FEE} fee charged.")
        self.view_balance()
