# encapsulation in python

class BankAccount:
    def __init__(self, balance):
        self.balance = balance

acc = BankAccount(1000)
print(acc.balance)
acc.balance = -1000
print(acc.balance)

class BankAccount:
    def __init__(self, balance):
        self._balance = balance
    # def get_balance(self):
    #     return self.__balance
    # def set_balance(self, amount):
    #     if amount >= 0:
    #         self.__balance = amount
    #     else:
    #         print("Invalid amount")

acc = BankAccount(1000)
print(acc._balance)