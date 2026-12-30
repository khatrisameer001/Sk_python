# run-time polymorphism (overriding)
# class Hello:
#     def test(self):
#         print("hello -> test function")

# class Demo(Hello):
#     def test(self):
#         super().test()
#         print("test function")

# d = Demo()
# d.test()

# ===================
# class Hello:
#     a = 10
#     def test(self):
#         print("hello -> test function")

# class Demo(Hello):
#     a = 99
#     def test(self):
#         super().test()
#         print("test function -> ",self.a, super().a)

# d = Demo()
# d.test()

# =============== try-except

try:
    a = 10
    b = 0
    c = a/b
    print(c)
except ZeroDivisionError:
    print("can't div by zero")

# try:
#     a = int(input("Enter number :"))
#     print(a)
# except ValueError:
#     print("enter proper value")
# finally:
#     print("this is finally block")
    # stop loading
