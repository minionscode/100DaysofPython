# types of inheritance in python
# single inheritance A -> B
# class Animal:
#     def eat(self):
#         print("Animal is eating")
# class Dog(Animal):
#     def bark(self):
#         print("Dog is barking")
# d = Dog()
# d.eat()
# d.bark()

# multilevel inheritance A -> B -> C
# class Animal:
#     def eat(self):
#         print("Animal is eating")
# class Dog(Animal):
#     def bark(self):
#         print("Dog is barking")
# class Puppy(Dog):
#     def weep(self):
#         print("Puppy weeps")
# p = Puppy()
# p.eat()
# p.bark()
# p.weep()

# hierarchical inheritance A -> B, C
# class Animal:
#     def eat(self):
#         print("Animal is eating")
# class Dog(Animal):
#     def bark(self):
#         print("Dog is barking")
# class Cat(Animal):
#     def meow(self):
#         print("Cat meows")
# c = Cat()
# c.eat()
# c.meow()
# c.bark()

# multiple inheritance A, B -> C
# class Father:
#     def skills(self):
#         print("Gardening")
# class Mother:
#     def skills(self):
#         print("Cooking")
# class Child(Mother, Father):
#     pass

# c = Child()
# print(Child.mro())
# c.skills()