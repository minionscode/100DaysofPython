# IS - A relationship
# class Animal:
#     def eat(self):
#         print("Eating")
# class Dog(Animal):
#     def bark(self):
#         print("Barking")

# HAS - A relationship
# class Engine:
#     def start(self):
#         print("Engine started")
# class Car:
#     def __init__(self):
#         self.engine = Engine()
#     def start_car(self):
#         self.engine.start()
# c1 = Car()
# c1.start_car()

class Address:
    def __init__(self, city):
        self.city = city
class Student:
    def __init__(self, name, city):
        self.name = name
        self.city = Address(city)