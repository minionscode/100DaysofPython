# Student management mini app
students = []
def add_student():
    try:
        name = input("Enter student name: ")
        marks = int(input("Enter marks: "))
        students.append({"name": name, "marks": marks})
        print("Student added successfully")
    except ValueError:
        print("Marks must be a number")

def view_students():
    if not students:
        print("No student available")
    else:
        for s in students:
            print(s["name"], "->", s["marks"])

def search_student():
    name = input("Enter name to search: ")
    for s in students:
        if s["name"].lower() == name.lower():
            print("Found: ", s["name"], s["marks"])
            return
        print("Student not found")

def average_marks():
    if not students:
        print("No data to calculate average marks")
        return
    total = sum(s["marks"] for s in students)
    average = total/len(students)
    print("Average marks: ", average)

while True:
    print("\n1. Add Student")
    print("\n2. View Students")
    print("\n3. Search Student")
    print("\n4. Average Marks")
    print("\n5. Exit")

    choice = input("Enter choice: ")

    match choice:
        case "1":
            add_student()
        case "2":
            view_students()
        case "3":
            search_student()
        case "4":
            average_marks()
        case "5":
            print("Exiting the program. Bye")
            break
        case _:
            print("Invalid choice")