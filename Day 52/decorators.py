# function as a variable
# def hello():
#     print("Hello")
# a = hello
# a()

# function inside a function
# def outer():
#     def inner():
#         print("Inner function")
#     inner()
# outer() # outer() -> inner() -> Inner function

# function returning a function
# def outer():
#     def inner():
#         print("Inner function")
#     return inner
# a = outer()
# a() # outer() ne jo return kia wo a me store hua to matlab a ab humara inner() hai. to a() ko call lagana matlab inner() ko call lagana. 

# function as an argument
# def shout(func):
#     func()
# def hello():
#     print("Hello")
# shout(hello) # shout(hello) -> hello() -> Hello

# def mydecorator(func):
#     def wrapper(a, b):
#         print("Function started")
#         func(a, b)
#         print("Function ended")
#     return wrapper

# @mydecorator # python andar likh rha hai ki add = mydecorator(add)
# def add(a, b):
#     print(a + b)

# # add = mydecorator(add)
# add(2, 5) # add(2, 5) -> wrapper(2, 5) -> print(Function started), 7, print(Function ended) -> program end

# def mydecorator(func):
#     def wrapper(*args, **kwargs):
#         print("Function started")
#         func(*args, **kwargs)
#         print("Function ended")
#     return wrapper

# @mydecorator
# def show():
#     print("Hello")

# @mydecorator 
# def add(a, b):
#     print(a + b)

# show()
# add(2, 5)

import time

def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        func(*args, **kwargs)
        end = time.time()
        print("Time taken:", end - start)
    return wrapper

@timer
def slow():
    for i in range(1000000000):
        pass
slow()