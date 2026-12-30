# decorators

# def myDeco(fun):
#     print("myDeco function")
#     fun()

# def test():
#     print("test function")

# myDeco(test)

# ===================

# def myDeco(fun):
#     print("myDeco function")
#     # fun()

# @myDeco
# def test():
#     print("test function")

# test

# ================

# def myDeco(fun):
#     print("myDeco function")
#     def inner_fun():
#         print("===== 1")
#         fun()
#         print("===== 2")
#     return inner_fun

# @myDeco
# def test():
#     print("test function")

# test()

# ==================

# def myDeco(fun):
#     print("myDeco function")
#     def inner_fun(arg1, arg2):
#         print("===== 1 -> ",arg1,arg2)
#         fun(arg1)
#         print("===== 2")
#     return inner_fun

# @myDeco
# def test(name):
#     print("test function ->",name)

# test("cdmi",100)


#========================================

# Object and class



# a = 100
# class Demo:
    # a = 10 #define
    # def test(self,b) :
        # a = 10
        # print("test function -> ",self.a,b)

# dd = Demo()
# print(dd.a)
# dd.test(180)
# print(a)

# ff = Demo()
# ff.a = 664
# gg = []
# gg.append(Demo())

# gg = [Demo(),Demo()]
# gg[0].test(55)

