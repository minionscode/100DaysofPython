from storage import StudentStorage
from manager import StudentManager

StudentStorage.init_file()

while True:
    print("\n1. Add Student")
    print("\n2. View Students")
    print("\n3. Exit")
    
    choice = input("Enter choice: ")
    if choice == "1":
        StudentManager.add_student()
    elif choice == "2":
        StudentManager.view_students()
    elif choice == "3":
        break