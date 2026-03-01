# variable -> variable koi value store nahi kr rha hota wo value ka reference store kar raha hota hai
# a = 10
# b = a
# print(id(a))
# print(id(b))

# stack vs heap
# stack -> references & function calls
# heap -> object
# a = 10  => a -> stack, 10 -> heap, pointing hai wo stack to heap hori hai.

# mutability vs immutability
# x = 10
# y = x
# y += 10

# print(x)
# print(y)

# a = [1, 2]
# b = a
# b.append(3)
# print(a)
# print(b)

# def update(lst):
#     lst.append(4)

# nums = [1, 2, 3]
# update(nums)
# print(nums)

# def update(x):
#     x = x + 1
# a = 10
# update(a)
# print(a)

# def add_item(item, items=None):
#     if items is None:
#         items = []
#     items.append(item)
#     return items
# items = [1, 2, 3]
# print(add_item(1)) # apne aap list initialize hogyi
# print(add_item(2, items))
# print(items)

# shallow copy vs deep copy

import copy

a = [[1, 2], [3, 4]]
b = copy.copy(a) # outer list jo hogi wo duplicate hojayegi but inner lists ka same reference rahega
c = copy.deepcopy(a) # puri nayi list banegi

c.append([5, 6]) # outer list 
c[0].append(3) # inner list
print(c)
print(a)