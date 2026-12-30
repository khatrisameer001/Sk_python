# for i in range(1,11):
#     if i%2==1:
#         # break
#         continue
#     print(i)
#===================== 
# # Optional parameter
# def test(a=0):
#     print(a)

# def test2(b,a=0):
#     print(a,b)

# test2(54)
# test2(10,45)
#=================
# named parameter
# def test(a:int, b:int = 0):
#     print(a,b)

# test(b=56,a=15)
# test(a=15)
# test(10,99)
#======================
# # set - unique data collection
# # not work on sequence
# # a = {}
# a = {10,20,30,40,20,30,20,65,76}

# # a.add(10)
# # a.clear()
# print(type(a), a)
# # a.pop()
# # a.remove(10)

# b = {10,20,300,50}
# # print(a.difference(b))

# # a.difference_update(b)
# # print("b = ", b)

# # print(a.intersection(b))

# # a.update({1,2,3})
# a.update([1,2,3])

# print("a = ",a)
#====================
# Dictionary
# key-value pair
# {key:value}

# a = {"name":"cdmi","phone":"9033335009","add":"katargam"}

# print(a)
# print(a["name"])
# print(a.get("name2","-"))
# a.pop("name")
# a.clear()

# for e in a.keys():
#     print(e," -> ", a[e])

# for v in a.values():
#     print(v)

# for k,v in a.items():
#     print(k," => ",v)

# a.popitem()

# a["name"] = "creative"

# print(a)