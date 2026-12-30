data = list([
    {"name":"AAA","roll":1,"marks":{"S1":85,"S2":89,"S3":76,"S4":77}},
    {"name":"BBB","roll":2,"marks":{"S1":65,"S2":91,"S3":83,"S4":70}}
    ])


print("name","roll","s1","s2","s3","s4","Total",sep=("\t"))


find =1

for element in data:
    if element["roll"] != find:
        continue
    print(element["name"],element["roll"],sep=("\t"),end=("\t"))
    total=0
    for markK,markV in element["marks"].items():
        print(markV,end=("\t"))
        total+=markV

    print(total)