# function as a variable
# def greet():
#     print("Hello")
# x = greet
# x()

# nested functions
# def outer():
#     def inner():
#         print("Inner function")
#     inner()

# outer()
# inner()

# def outer():
#     x = 10
#     def inner():
#         nonlocal x
#         x += 5
#         print(x)
#     return inner

# x = outer() # x = 10, return inner -> outer function jo hai wo end ho chuka hai
# x()
# print(x.__closure__)

# def counter():
#     count = 0
#     def increment():
#         nonlocal count
#         count += 1
#         return count
#     return increment

# c = counter() # count = 0, return increment -> counter() end
# print(c()) # nonlocal keyword se local variable ko access krega aur fir usme 1 add krke return kardega
# print(c())
# print(c())

# def power(n):
#     def calculate(x):
#         return x**n
#     return calculate

# square = power(2)
# cube = power(3)
# print(square(3))
# print(cube(3))

def mydecorator(func):
    def wrapper():
        print("Started")
        func()
        print("Ended")
    return wrapper