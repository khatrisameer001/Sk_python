a=int(input("Enter number :"))
print(a)
sum=0

while a>0 :
    rem=a%10
    a=a//10
    print(rem)
    sum=sum+rem

print("Total->",sum)