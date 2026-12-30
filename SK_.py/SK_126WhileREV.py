a=int(input("Enter number :"))
print(a)
rev=0

while a>0 :
    rem=a%10
    a=a//10
    print(rem)
    rev=rev*10+rem
    

print("Revised number->",rev)
