# inheritance in python
# class Animal:
#     def eat(self):
#         print("Animal is eating.")
# class Dog(Animal):
#     def bark(self):
#         print("Dog is barking")

# d1 = Dog()
# d1.bark()
# d1.eat()

# class Person:
#     def __init__(self, name):
#         self.name = name

# class Student(Person):
#     def __init__(self, name, marks):
#         super().__init__(name)
#         self.marks = marks

# s1 = Student("Aman", 90)
# print(s1.name)

class Animal:
    def sound(self):
        print("Animal makes sound")

class Dog(Animal):
    def sound(self):
        super().sound()

d1 = Dog()
d1.sound()