import csv
from student import Student

FILENAME = "students.csv"

class StudentStorage:
    @staticmethod
    def init_file():
        try:
            with open(FILENAME, "r"):
                pass
        except FileNotFoundError:
            with open(FILENAME, "w", newline="") as f:
                f.write("Name, Marks, Age\n")
    @staticmethod
    def save_student(student):
        with open(FILENAME, "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([student.name, student.marks, student.age])
    @staticmethod
    def get_all_students():
        students = []
        with open(FILENAME, "r") as f:
            reader = csv.reader(f)
            next(reader)
            for row in reader:
                students.append(Student(row[0], row[1], row[2]))
            return students