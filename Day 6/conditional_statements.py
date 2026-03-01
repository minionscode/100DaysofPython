#Conditional Statements
# number = int(input("Enter any number: "))
# if number > 0:
#     print("Number is positive")
# elif number < 0:
#     print("Number is negative")
# else:
#     print("Number is zero")
age = int(input("Enter your age: "))
has_voter_card = input("Do you have water id card, answer Y/N: ")
if age > 18:
    print("Adult")
    if has_voter_card == "Y":
        print("Can vote")


