# oops in python
# class Student:
#     pass

# s1 = Student()
# s1.name = "aman"
# s1.marks = 90
# print(s1.name, s1.marks)

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
    def show(self):
        print("Name:", self.name)
        print("Marks:", self.marks)
s1 = Student("Aman", 90)
s2 = Student("Riya", 85)
# print(s1.name)
s1.show()
s2.show()