# def hello(func):
#     print("hello")
#     func()

# @hello
# def fun1():
#     print("this is fun1")

# fun1

# ===================

# def hello(func):
#     def inner_fun(a):
#         print("hello")
#         if a!=0 :
#             func()
#     return inner_fun

# @hello
# def fun1():
#     print("this is func1")

# fun1(0)

# ======================

# a = [10,20,30,40,50]
# b = []

# for n in a:
#     b.append(n*5)

# b = [n*5 for n in a]

# print(b)

# =================
# matrix = [[1, 2], [3, 4]]
# flattened_list = [num for row in matrix for num in row]
# print(flattened_list)

# ===================
from functools import reduce

def test(a,b):
    print(a,b)
    return a*b

numbers = [1, 2, 3, 4, 5]
# total = reduce(lambda x, y: x + y, numbers)
total = reduce(test, numbers)
print(f"Sum of numbers: {total}")

