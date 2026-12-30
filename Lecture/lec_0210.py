# # Constructor / Init Block
# class Demo:
#     a = 0
#     b = 0
#     def __init__(self,a,b=0) :
#         print("constructor")
#         print("a =",a,"b =",b)
#         self.a = a
#         self.b = b

# d = Demo(12,50)
# print(d.a)

# # Inheritance
# 1. single
# 2. multiple
# 3. multilevel
# 4. hierarchical
# 5. hybrid

#==========  Single
# class Parent:
#     def __init__(self):
#         print("parent class")

# class Child(Parent):
#     def __init__(self):
#         super().__init__()
#         print("child class")

# c = Child()

#=============

# class Parent:
#     def __init__(self, name):
#         print("parent class", name)

# class Child(Parent):
#     def __init__(self):
#         super().__init__("test name")
#         print("child class")

# c = Child()

# #==========  MultiLevel
# class A:
#     def __init__(self):
#         print("class A")
    
# class B(A):
#     def __init__(self):
#         super().__init__()
#         print('class B')

# class C(B):
#     def __init__(self):
#         super().__init__()
#         print('class c')

# c = C() 

#==========  Multiple
# class A:
#     def __init__(self):
#         print("class a")

# class B:
#     def __init__(self):
#         super().__init__()
#         print("class b")

# class C(B,A):
#     def __init__(self):
#         super().__init__()
#         print('class c')

# c = C()

#==========  Hiererchical
# class A:
#     def __init__(self):
#         print("class a")

# class B(A):
#     def __init__(self):
#         super().__init__()
#         print("class b")

# class C(A):
#     def __init__(self):
#         super().__init__()
#         print("class c")

# b = B()
# c = C()

#====================Hybrid

class A:
    def __init__(self):
        print("class a")

class B(A):
    def __init__(self):
        super().__init__()
        print("class b")

class C(A):
    def __init__(self):
        super().__init__()
        print("class c")

class D(C,B):
    def __init__(self):
        super().__init__()
        print("class d")

d = D()

