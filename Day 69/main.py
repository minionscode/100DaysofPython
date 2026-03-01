import time
from models import Student, Task
from storage import save, load
from logger_config import logger

def create_profile():
    name = input("Enter name: ")
    course = input("Enter course: ")
    student = Student(name, course)
    save(student)
    logger.info("Profile created")
    return student

def dashboard(student):
    print("\n==== Dashboard ====")
    print(f"Name: {student.name}")
    print(f"Course: {student.course}")
    print(f"Tasks: {len(student.tasks)}")
    print(f"Notes: {len(student.notes)}")

def add_task(student):
    title = input("Task title: ")
    student.tasks.append(Task(title))
    save(student)
    logger.info("Task added")

def view_tasks(student):
    for i, t in enumerate(student.tasks, 1):
        status = "✔" if t.completed else "❌"
        print(f"{i}. {t.title} [{status}]")

def complete_task(student):
    view_tasks(student)
    try:
        i = int(input("Enter task number: ")) - 1
        student.tasks[i].completed = True
        save(student)
        logger.info("Task completed")
    except:
        print("Invalid input")

def add_note(student):
    note = input("Enter note: ")
    student.notes.append(note)
    save(student)
    logger.info("Note added")

def study_timer():
    mins = int(input("Enter minutes"))
    print("Study started...")
    time.sleep(mins * 60)
    print("Break time")

def main():
    student = load() or create_profile()
    while True:
        dashboard(student)

        print("""
                1. Add Task
                2. View Tasks
                3. Complete Task
                4. Add Note
                5. Study Timer
                6. Exit
                """)
        
        choice = input("Enter choice: ")
        if choice == "1":
            add_task(student)
        elif choice == "2":
            view_tasks(student)
        elif choice == "3":
            complete_task(student)
        elif choice == "4":
            add_note(student)
        elif choice == "5":
            study_timer()
        elif choice == "6":
            break

if __name__ == "__main__":
    main()