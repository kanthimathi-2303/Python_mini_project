#!/usr/bin/env python3

'''
1.Write a Python class BankAccount that manages a simple bank account with the following features: 
Requirements:
	Initialize with account number, holder name, and initial balance (default 0)
	Implement deposit(amt) method that adds money (must be positive)
	Implement withdraw(amt) method that removes money (check sufficient balance)
	Implement get_balance() method to return current balance
	Implement transfer(amt, target_account) to transfer money to another account
	Maintain transaction history (list of all transactions with type, amt, and timestamp)
	Implement __str__() for readable representation
'''
from datetime import datetime

class BankAccount:
    def __init__(self, acc_no, name, balance=0):
        self.acc_no = acc_no
        self.name = name
        self.balance = balance
        self.transaction_history = []
        
        if balance > 0:
            self._add_transaction("Initial Deposit", balance)

    def _add_transaction(self, trans_type, amt):
        self.transaction_history.append({
            "type": trans_type,
            "amt": amt,
            "timestamp": datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        })

    def deposit(self, amt):
        if amt <= 0:
            raise ValueError("Deposit amt must be positive")
        
        self.balance += amt
        self._add_transaction("Deposit", amt)

    def withdraw(self, amt):
        if amt <= 0:
            raise ValueError("Withdrawal amt must be positive")
        
        if amt > self.balance:
            raise ValueError("Insufficient balance")
        
        self.balance -= amt
        self._add_transaction("Withdraw", amt)

    def get_balance(self):
        print("Balance of account_no: ",self.acc_no,"is",self.balance)

    def transfer(self, amt, target_account):
        if amt <= 0:
            raise ValueError("Transfer amt must be positive")
        
        if amt > self.balance:
            raise ValueError("Insufficient balance")
        
        self.balance -= amt
        target_account.balance += amt
        
        self._add_transaction(f"Transfer to {target_account.acc_no}", amt)
        target_account._add_transaction(f"Transfer from {self.acc_no}", amt)

    def __str__(self):
        return f"Account[{self.acc_no}] - {self.name}, Balance: ₹{self.balance}"

acc1 = BankAccount("101", "Kanthi", 5000)
acc2 = BankAccount("102", "mathi", 2000)

acc1.deposit(1000)
acc1.withdraw(500)
acc1.transfer(2000, acc2)
acc2.get_balance()

print(acc1)
print(acc2)

print("\nTransaction History for acc1:")
for t in acc1.transaction_history:
    print(t)

print("\nTransaction History for acc2:")
for t in acc2.transaction_history:
    print(t)
