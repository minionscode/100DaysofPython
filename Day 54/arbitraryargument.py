# *args, **kwargs

# *args

# def show(*args):
#     print(args)
# show(1, 2, 3, 4, 5, 6, 7, 8, 9) #*args -> any number of inputs ko tuple ki form me convert kar denge. type -> positional arguments

# def add(*args):
#     total = 0
#     for s in args:
#         total += s
#     return total

# result = add(1, 2, 3, 4, 5)
# print(result)

# def show(a, *args):
#     print(a, args)
# show(1, 2, 3, 4, 5, 6, 7, 8, 9)

# **kwargs

# def show(**kwargs):
#     for key, value in kwargs.items():
#         print(f"{key}, {value}")
# show(name = "Aman", marks = 90, age = 15) # **kwargs any number of arguments leta hai aur internally use dictionary me convert kardeta hai.

# def show(a, *args, **kwargs):
#     print(a, args, kwargs)

# show(1, 2, 3, 4, name = "Aman", marks = 90)

def mydecorator(func):
    def wrapper(*args, **kwargs):
        print("Function started")
        func(*args, *kwargs)
        print("Function ended")
    return wrapper

@mydecorator
def show(*args):
    print(args)
show(1, 2, 3, 4, 5, 6, 7, 8, 9)
