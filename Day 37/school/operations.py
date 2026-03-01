from . import storage

def add_student():
    name = input("Enter name: ")
    marks = input("Enter marks: ")
    age = input("Enter age: ")
    storage.save_student(name, marks, age)
    print("Student added successfully.")

def view_students():
        students = storage.get_all_students()
        print("\n---Students List---")
        for row in students:
            print(row)

def search_student():
    name = input("Enter name to search: ")
    students = storage.get_all_students()
    for row in students:
        if row[0].lower() == name.lower():
            print("Found:", row)
            return
    print("Student not found")

def update_student():
    name = input("Enter name to update: ")
    new_marks = input("Enter new marks: ")
    new_age = input("Enter new age: ")
    result = storage.update_student_in_file(name, new_marks, new_age)
    if result:
        print("Student updated successfully")
    else:
        print("Student not found")

def delete_student():
    name = input("Enter name to delete: ")
    result = storage.delete_student_from_file(name)
    if result:
        print("Student deleted successfully")
    else:
        print("Student not found")