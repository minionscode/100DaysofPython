# Nested Functions
# def outer():
#     print("Baahar wala function")
#     def inner():
#         print("Andar wala function")
#     inner()
# outer()  # outer() -> Baahar wala function -> inner() -> Andar wala function

# x = 10
# def outer():
#     x = 20
#     def inner():
#         x = 30
#         print("Inner x:", x)
#     inner()
#     print("Outer x:", x)
# outer()
# print("Global x:", x)  # outer() -> inner() -> Inner x: 30 -> Outer x: 20 -> Global x: 10

# def outer():
#     x = 20
#     def inner():
#         nonlocal x
#         x = 30
#     inner()
#     print(x)
# outer() # outer() -> inner() -> change the value of x from 20 to 30 as it is using the value of x from the parent function -> 30

# x = "Global"
# def outer():
#     x = "Enclosing"
#     def inner():
#         x = "Local"
#         print(x)
#     inner()
#     print(x)
# outer()
# print(x) # outer() -> inner() -> Local -> Enclosing -> Global