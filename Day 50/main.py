from storage import BankStorage
from manager import BankManager

BankStorage.init_file()

while True:
    print("\n1. Create Account")
    print("\n2. View Accounts")
    print("\n3. Deposit")
    print("\n4. Withdraw")
    print("\n5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        BankManager.create_account()
    elif choice == "2":
        BankManager.view_accounts()
    elif choice == "3":
        BankManager.deposit()
    elif choice == "4":
        BankManager.withdraw()
    elif choice == "5":
        break
    else:
        print("Invalid choice")