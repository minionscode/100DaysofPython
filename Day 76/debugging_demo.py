# def divide_by_zero():
#     print(10/0)
# divide_by_zero()

# def find_even(nums):
#     for n in nums:
#         print("Checking:", n)
#         if n % 2 == 0:
#             return True
#         else:
#             return False
# find_even([1, 3, 5, 8])

# import pdb

# def calculate():
#     x = 10
#     y = 0
#     pdb.set_trace()  # Execution pauses here
#     result = x / y
#     print(result)

# calculate()


def func1():
    func2()

def func2():
    func3()

def func3():
    print(10/0)

func1()