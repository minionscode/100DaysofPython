import csv

FILENAME = "students.csv"

def init_file():
    try:
        with open("students.csv", "r"):
            pass
    except FileNotFoundError:
        with open("students.csv", "w") as f:
            f.write("Name, Marks, Age\n")

def save_student(name, marks, age):
    with open(FILENAME, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([name, marks, age])

def get_all_students():
    students = []
    with open(FILENAME, "r") as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            students.append(row)
    return students

def update_student_in_file(name, new_marks, new_age):
    updated_rows = []
    found = False
    with open(FILENAME, "r") as f:
        reader = csv.reader(f)
        header = next(reader)
        updated_rows.append(header)
        for row in reader:
            if row[0].lower() == name.lower():
                updated_rows.append(row[0], new_marks, new_age)
                found = True
            else:
                updated_rows.append(row)
    if found:
        with open(FILENAME, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerows(updated_rows)
    return found

def delete_student_from_file(name):
    updated_rows = []
    found = False
    with open(FILENAME, "r") as f:
        reader = csv.reader(f)
        header = next(reader)
        updated_rows.append(header)
        for row in reader:
            if row[0].lower() == name.lower():
                found = True
            else:
                updated_rows.append(row)
    if found:
        with open(FILENAME, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerows(updated_rows)
    return found