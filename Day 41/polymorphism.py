# polymorphism in python
class Animal:
    def sound(self):
        print("Animal makes sound")
class Dog(Animal):
    def sound(self):
        print("Dog barks")
class Cat(Animal):
    def sound(self):
        super().sound()
        print("Cat meows")

a1 = Animal()
d1 = Dog()
c1 = Cat()
a1.sound()
d1.sound()
c1.sound()