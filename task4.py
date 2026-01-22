'''Task 4: Implement a class BankAccount that:
        
Uses encapsulation for balance (private variable).
Provides public methods deposit, withdraw, and get_balance.
Add docstrings to simulate abstraction.'''

class BankAccount:
    def __init__(self, initial_balance=0):
        """Initialize bank account with balance"""
        self.__balance = initial_balance
    
    def deposit(self, amount):
        """Add money to account"""
        if amount > 0:
            self.__balance += amount
    
    def withdraw(self, amount):
        """Remove money from account"""
        if 0 < amount <= self.__balance:
            self.__balance -= amount
    
    def get_balance(self):
        """Get current balance"""
        return self.__balance