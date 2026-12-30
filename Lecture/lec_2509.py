# data = list([
#     {"name":"AAA","roll":1,"marks":{"S1":85,"S2":89,"S3":76,"S4":77}},
#     {"name":"BBB","roll":2,"marks":{"S1":65,"S2":91,"S3":83,"S4":70}}
# ])

# print("data -> ",data)
# print("data[0] -> ", data[0])
# print("data[0]['name'] -> " , data[0]["name"])
# print("data[0]['marks'] -> " , data[0]["marks"])
# print("data[0]['marks']['S1'] -> " , data[0]["marks"]["S1"])

# for i in range(len(data)) :
#     print(data[i]["name"])
#     print()

# print("Name","Roll","s1","s2","s3","total",sep="\t")
# for element in data:
#     print(element["name"],element["roll"],sep="\t",end="")
#     total=0
#     for markK, markV in element["marks"].items():
#         print(markV,end="\t")
#         total+=markV
#     print(total)


#====================================
# find = 2

# print("Name","Roll","s1","s2","s3","s4","total",sep="\t")
# for element in data:
#     if(element["roll"] != find):
#         continue
#     print(element["name"],element["roll"],sep="\t",end="\t")
#     total=0
#     for markK, markV in element["marks"].items():
#         print(markV,end="\t")
#         total+=markV
#     print(total)

#====================================
# nameList = list(map(lambda e: e["name"], data))
# print(nameList)

#=======================================================================
#string function
# aa = "HELLO"

# print(aa.capitalize())
# print(aa.upper())
# print(aa.count("k"))
# print(len(aa))
# print(aa.lower)
# print(aa.)

# for t in aa:
#     print(t)

# print(aa)
#==================================================================


# generator

# def test():
#     for i in range(5):
#         print("-> ", i)
#         yield i

# tt = test()
# for ele in tt:
#     print(ele)

#========================================================

# lambda function

# add = lambda a,b : a+b
# sub = lambda a,b : a-b
# print(add(10,50))
# print(sub(50,10))

# a = [1,2,3,4,5]
# newList = list(map(lambda pp: pp*pp*pp, a))
# print(newList) 

#========================================================
