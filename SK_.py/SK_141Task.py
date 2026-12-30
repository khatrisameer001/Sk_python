# sum=0
# a=[10,20,30,40,50]
# for i in range(len(a)):
#     sum=sum+(a[i])

# print("sum ->",sum)


a=[10,10,10,20,30,30,30,40,50,50,60,60]
for i in range(len(a)-1, -1,-1):     
    for j in range(len(a)-1, i,-1):
        if a[i]==a[j]:
            a.remove(a[i])

print("a ->",a)
