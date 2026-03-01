# dunder methods in python ( comparison )
# __eq__
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
    def __eq__(self, other):
        return self.marks == other.marks
    # def __lt__(self, other):
    #     return self.marks < other.marks
    def __gt__(self, other):
        return self.marks > other.marks
s1 = Student("Aman", 70)
s2 = Student("Riya", 80)
print(s1 == s2)
# print(s1 < s2)
# print(s2 > s1)
students = [
    Student("Aman", 90),
    Student("Riya", 75),
    Student("Sam", 95)
]
students.sort()
for s in students:
    print(s.name, s.marks)