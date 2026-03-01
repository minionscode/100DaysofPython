import csv
from account import Account

FILENAME = "accounts.csv"

class BankStorage:
    @staticmethod
    def init_file():
        try:
            with open(FILENAME, "r"):
                pass
        except FileNotFoundError:
            with open(FILENAME, "w", newline="") as f:
                f.write("AccNo, Name, Balance\n")
    
    @staticmethod
    def save_account(acc):
        with open(FILENAME, "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([acc.acc_no, acc.name, acc.balance])

    @staticmethod
    def get_all_accounts():
        accounts = []
        with open(FILENAME, "r") as f:
            reader = csv.reader(f)
            next(reader)
            for row in reader:
                accounts.append(Account(row[0], row[1], float(row[2])))
        return accounts
    
    @staticmethod
    def overwrite_accounts(accounts):
        with open(FILENAME, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["AccNo", "Name", "Balance"])
            for acc in accounts:
                writer.writerow([acc.acc_no, acc.name, acc.balance])