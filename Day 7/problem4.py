#Grade calculator
marks = int(input("Enter your marks: "))
if marks > 90:
    print("Grade A")
elif marks > 50 and marks <= 90:
    print("Grade B")
elif marks > 30 and marks <=50:
    print("Grade C")
elif marks > 0 and marks <= 30:
    print("Grade D")
else:
    print("Invalid marks")