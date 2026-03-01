from dataclasses import dataclass, field
from typing import List

@dataclass
class Task:
    title: str
    completed: bool = False

@dataclass
class Student:
    name: str
    course: str
    tasks: List[Task] = field(default_factory=list)
    notes: List[str] = field(default_factory=list)