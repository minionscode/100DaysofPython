# class Student:
#     def __init__(self, name, marks):
#         self.name = name
#         self.marks = marks

# s1 = Student("Harshit", 90)
# print(s1)

# from dataclasses import dataclass

# @dataclass
# class Student:
#     name: str
#     marks: int
#     def __post_init__(self):
#         print("Student created")

# s1 = Student("Harshit", 90)
# s2 = Student("Riya", 95)
# print(s1 == s2)

# @dataclass
# class User:
#     name: str
#     age: int = 18
#     active: bool = True

# user1 = User("Alice")
# user2 = User("Bob", 25)

# print(user1)
# print(user2)

# from dataclasses import dataclass
# from dataclasses import field

# @dataclass
# class Product:
#     name: str
#     tags: list = field(default_factory=list)

# p1 = ("Laptop", ["i5", "8GB RAM"])
# print(p1)
# p2 = ("Laptop", ["i7", "16GB RAM"])
# print(p2)

from dataclasses import dataclass

@dataclass(frozen=True)
class Point:
    x: int
    y: int

p1 = Point(5, 7)
p1.x = 6
print(p1)

