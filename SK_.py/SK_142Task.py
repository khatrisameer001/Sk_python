# S1=int(input("Enter S1 :"))
# S2=int(input("Enter S2 :"))
# S3=int(input("Enter S3 :"))
# S4=int(input("Enter S4 :"))


# data = {"name":"AAA","roll":1,"marks":{"S1":S1,"S2":S2,"S3":S3,"S4":S4}}
data = [{"name":"AAA","roll":1,"marks":{"S1":85,"S2":89,"S3":76,"S4":77}},{"name":"BBB","roll":2,"marks":{"S1":65,"S2":91,"S3":83,"S4":70}}]
# data = [{"name":"AAA","roll":1,"marks":{"S1":S1,"S2":S2,"S3":S3,"S4":S4}},{"name":"BBB","roll":2,"marks":{"S1":S1,"S2":S2,"S3":S3,"S4":S4}}]
# print(data["marks"]["S1"])
# sum=0
for i in data:
    for k,v in i["marks"].items():
        print(k," => ",v)
        # sum+=v

# print("total : ",sum)

# for k,v in data.items():
#     print(k,"=>",v) 
     
    