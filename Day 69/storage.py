import json
from dataclasses import asdict
from models import Task, Student

DATA_FILE = "student_data.json"

def save(student: Student):
    with open(DATA_FILE, "w") as f:
        json.dump(asdict(student), f, indent=4)

def load():
    try:
        with open(DATA_FILE) as f:
            data = json.load(f)
        tasks = [Task(**t) for t in data.get("tasks", [])]
        return Student(
            name = data["name"],
            course=data["course"], 
            tasks = tasks,
            notes = data.get("notes", [])
        )
    except FileNotFoundError:
        return None