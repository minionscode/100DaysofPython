# reference counting
# a = []
# b = a
# c = a
# del a # a ka reference list se hata do
# del b # reference count = 1
# del c # reference count = 0

# cyclic references 
# a = []
# b = []
# a.append(b) # a -> b
# b.append(a) # b -> a

# import gc
# print(gc.isenabled())
# gc.collect()

# memory leak
# leak = []

# def process(data):
#     leak.append(data)

# circular reference leak
# class A:
#     def __init__(self):
#         self.b = None
# class B:
#     def __init__(self):
#         self.a = None

# a = A()
# b = B()

# a.b = b
# b.a = a

# import gc

# class Demo:
#     def __del__(self):
#         print("Object deleted")

# def create():
#     obj = Demo()
# create() # create() -> object create hojayega -> del -> reference count ko 0 kardega


import gc

class A:
    def __del__(self):
        print("A deleted")
class B:
    def __del__(self):
        print("B deleted")

a = A()
b = B()

a.b = b
b.a = a

del a
del b

gc.collect()