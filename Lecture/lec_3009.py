# is keyword
# a = [10,20,30] 
# b = [10,20,30]

# c = [10,20,30]
# c = a
# print(a == c)
# print(a is c)

# in keyword
# a = [10,20,30,40,50,100]
# print(100 in a)

# del keyword
# a = 10
# print(a)
# del a

# print(a)

#==================  Math function
# import math 
# as m

# print(math.pi)
# print(min(10,2))
# print(max(10,50))
# print(abs(-15))
# print(pow(2,4))

# print(math.sqrt(25))
# print(math.ceil(15.5))
# print(math.floor(15.5))
# print(math.factorial(5))


#==================  Datetime function
# import datetime as dt

# d = dt.datetime.now()
# # print(d)

# # print("date -> " , d.date())
# # print("time -> " , d.time())

# date = d.strftime("%d/%m/%Y") 
# print('Date String:', date)

#====================

#==== Python List Comprehensions ====#

a = [10,20,30,40,50]
b = []
b
# way-1
# for i in a:
#     b.append(i*i)

# print("a -> ", a)
# print("b -> ", b)

# way-2
# def sq(i):
#     return i*i

# b = map(sq, a)

# print("a -> ", a)
# for i in b:
#     print(i)

# way-3
# b = map(lambda e : e*e, a)

# print("a -> ", a)
# print(list(b))
# for i in b:
#     print(i)

# ============
# l=['gautam','vivek','shailesh'] 
# l1=map(lambda list:list.capitalize(),l) 
# print(list(l1)) 

# a=['gautam','vivek','shailesh'] 
# b=[e.capitalize() for e in a]
# print(b)
#=============
# b = [i*i for i in a] 
# print(b)

#=========
# a=['gautam','vivek','shailesh'] 
# b=[e[0] for e in a]
# b = list(map(lambda e:e[0],a))
# print(b)    

#==============
# a = [1,2,3,4,5,6,7,8,9,10]

# def check(e):
#     return e%2==0
# b = filter(check,a)

# b = filter(lambda e:e%3==0, a)

# print(list(b))

#==================
from functools import reduce  
 
nums = [1, 2, 3, 4, 5] 
 
def sum(x,y): 
    return x*y 
ans = reduce(sum, nums) 
print(ans)