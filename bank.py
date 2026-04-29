
from abc import ABC
class BankAccount(ABC):
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance   
    def deposit(self, amount):
        self.__balance += amount
    def get_balance(self):
        return self.__balance
    def withdraw(self, amount):
        pass

class SavingsAccount(BankAccount):
    def withdraw(self, amount):
        if amount <= self.get_balance():
            print(f"{self.owner} withdrew {amount} from Savings")
        else:
            print("Insufficient balance")

class CurrentAccount(BankAccount):
    def withdraw(self, amount):
        print(f"{self.owner} withdrew {amount} from Current (Overdraft allowed)")

acc1 = SavingsAccount("Priya", 5000)
acc2 = CurrentAccount("Arjun", 3000)
acc1.deposit(1000)
acc2.deposit(2000)
accounts = [acc1, acc2]
for acc in accounts:
    acc.withdraw(2000)
    print("Balance:", acc.get_balance())
