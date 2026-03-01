# magic / dunder methods in python
# class Student:
#     def __init__(self, name, marks):
#         self.name = name
#         self.marks = marks
#     def __str__(self):
#         return f"Name: {self.name}, Marks: {self.marks}"
# s = Student("Aman", 90)
# print(s)

# class Team:
#     def __init__(self, team):
#         self.team = team
#     def __len__(self):
#         return len(self.team)
# t1 = Team(["Aman", "Riya", "Sam"])
# print(len(t1))

class Point:
    def __init__(self, x):
        self.x = x
    def __add__(self, other):
        return self.x + other.x
p1 = Point(10)
p2 = Point(20)
print(p1 + p2)