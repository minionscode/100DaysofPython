# csv based student management app
try:
    with open("students.csv", "r"):
        pass
except:
    with open("students.csv", "w") as f:
        f.write("Name, Marks, Age\n")

import csv
def add_student():
    name = input("Enter name: ")
    marks = input("Enter marks: ")
    age = input("Enter age: ")
    with open("students.csv", "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([name, marks, age])
    print("Student added successfully.")

def view_students():
    with open("students.csv", "r") as f:
        reader = csv.reader(f)
        next(reader)
        print("\n---Students List---")
        for row in reader:
            print(row)

def search_student():
    name = input("Enter name to search: ")
    found = False
    with open("students.csv", "r") as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            if row[0].lower() == name.lower():
                print("Found", row)
                found = True
                break
        if not found:
            print("Student not found")

def update_student():
    name = input("Enter name to update: ")
    updated_rows = []
    found = False
    with open("students.csv", "r") as f:
        reader = csv.reader(f)
        header = next(reader)
        updated_rows.append(header)
        for row in reader:
            if row[0].lower() == name.lower():
                print("Old Data:", row)
                new_marks = input("Enter new marks: ")
                new_age = input("Enter new age: ")
                updated_rows.append([row[0], new_marks, new_age])
                found = True
            else:
                updated_rows.append(row)
    if found:
        with open("students.csv", "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerows(updated_rows)
        print("Student updated successfully.")
    else:
        print("Student not found.")

def delete_student():
    name = input("Enter name to delete: ")
    updated_rows = []
    found = False
    with open("students.csv", "r") as f:
        reader = csv.reader(f)
        header = next(reader)
        updated_rows.append(header)
        for row in reader:
            if row[0].lower() == name.lower():
                found = True
            else:
                updated_rows.append(row)
    if found:
        with open("students.csv", "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerows(updated_rows)
        print("Student updated successfully.")
    else:
        print("Student not found.")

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
            add_student()
        case "2":
            view_students()
        case "3":
            search_student()
        case "4":
            update_student()
        case "5":
            delete_student()
        case "6":
            print("Exiting...")
            break
        case _:
            print("Invalid input.")