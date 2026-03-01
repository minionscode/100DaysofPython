from school import storage
from school import operations

storage.init_file()

while True:
    print("\n1. Add Student")
    print("\n2. View Students")
    print("\n3. Search Student")
    print("\n4. Update Student")
    print("\n5. Delete Student")
    print("\n6. Exit Student")

    choice = input("Enter your choice: ")

    match choice:
        case "1":
            operations.add_student()
        case "2":
            operations.view_students()
        case "3":
            operations.search_student()
        case "4":
            operations.update_student()
        case "5":
            operations.delete_student()
        case "6":
            print("Exiting...")
            break
        case _:
            print("Invalid input.")