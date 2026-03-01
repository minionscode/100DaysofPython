#Simple calculator
choice = int(input("Enter 1 to add, 2 to subtract, 3 to multiply and 4 to divide: "))
num1 = int(input("Enter number1: "))
num2 = int(input("Enter number 2: "))
if choice == 1:
    print("Sum: ", num1 + num2)
elif choice == 2:
    print("Difference: ", num1 - num2)
elif choice == 3:
    print("Product: ", num1 * num2)
elif choice == 4:
    print("Quotient: ", num1 / num2)
else:
    print("Invalid choice")