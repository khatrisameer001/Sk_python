# import array
# a=array.array('i',[12,13,14])
# print(a[0])

# from array import*
# a=array('i',[12,13,14])
# print(a[0])

# import array as arr
# a=arr.array('i',[])
# n=int(input('enter n='))
# for i in range(n):
#     a.append(int(input()))

# for i in range(n):
#     print('a[',i,']=',a[i])    

# pos=int(input('enter postion='))
# value=int(input('enetr value='))
# n=n+1
# a.insert(pos,value)
# for i in range(n):
#     print('a[',i,']=',a[i])

# import array as arr
# a=arr.array('i',[])
# n=int(input('enter n='))
# for i in range(n):
#     a.append(int(input()))

# for i in range(n):
#     print('a[',i,']=',a[i]) 

# a.remove(12)
# print(a)    

# import array as arr
# a=arr.array('i',[])
# n=int(input('enter n='))
# for i in range(n):
#     a.append(int(input()))

# for i in range(n):
#     print('a[',i,']=',a[i]) 

# a.pop()
# print(a)    

# import array as arr
# a=arr.array('i',[])
# n=int(input('enter n='))
# for i in range(n):
#     a.append(int(input()))

# for i in range(n):
#     print('a[',i,']=',a[i]) 

# a.reverse()
# print(a)


import array as arr
a=arr.array('i',[])
n=int(input('enter n='))
for i in range(n):
    a.append(int(input()))

cnt=int(input('enter no to be count='))

total=a.count(cnt)
print('nos to be  count in array=',total)