from account import Account
from storage import BankStorage

class BankManager:
    @staticmethod
    def create_account():
        acc_no = input("Enter account number: ")
        name = input("Enter name: ")
        balance = float(input("Enter opening balance: "))

        acc = Account(acc_no, name, balance)
        BankStorage.save_account(acc)
        print("Account created successfully")

    @staticmethod
    def view_accounts():
        accounts = BankStorage.get_all_accounts()
        print("\n---All Accounts---")
        for acc in accounts:
            print(acc)

    @staticmethod
    def deposit():
        acc_no = input("Enter account number: ")
        amount = float(input("Enter amount: "))

        accounts = BankStorage.get_all_accounts()
        for acc in accounts:
            if acc.acc_no == acc_no:
                acc.deposit(amount)
                BankStorage.overwrite_accounts(accounts)
                print("Amount deposited")
                return
        print("Account not found")

    @staticmethod
    def withdraw():
        acc_no = input("Enter account number: ")
        amount = float(input("Enter amount: "))

        accounts = BankStorage.get_all_accounts()
        for acc in accounts:
            if acc.acc_no == acc_no:
                if acc.withdraw(amount):
                    BankStorage.overwrite_accounts(accounts)
                    print("Amount withdrawn")
                else:
                    print("Insufficient Balance")
                return
        print("Account not found")