from storage import StudentStorage
from student import Student

class StudentManager:
    @staticmethod
    def add_student():
        name = input("Enter name: ")
        marks = input("Enter marks: ")
        age = input("Enter age: ")
        s = Student(name, marks, age)
        StudentStorage.save_student(s)
        print("Student added successfully")

    @staticmethod
    def view_students():
        students = StudentStorage.get_all_students()
        print("\n---Student List---")
        for s in students:
            print(s)