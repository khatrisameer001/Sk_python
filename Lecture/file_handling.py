fileName = "learn.txt"

# # =======  Write (w)
# file = open(fileName,'w')
# file.write("file handling.")
# file.close()

# # ======= Read (r)
# file = open(fileName,'r')
# fileData = file.read()
# print(fileData)
# file.close()

# # ======= append (a)
# file = open(fileName,'a')
# a = input("Enter message : ")
# file.write(f"\n{a}")
# file.close()

# # ======= Read & write (r+)
# file = open(fileName,'r+')
# print(file.read())
# file.write("\nthis is read and write")
# file.close()

# # ======= write & read
file = open(fileName, 'w+')
file.write("this is test from write & read")
file.seek(10)
print(file.read())
file.close()

# # ======= Append
# file = open(fileName, 'a+')
# file.write("\ngood morning")
# file.seek(0)
# file.write("\n good evening")
# file.seek(0)
# file.write("\n good afternoon")
# file.seek(0)
# print(file.read())
# file.close()


#====================

# file = open(fileName, 'a+')
# file.write("\n good morning")
# file.seek(0)
# print(file.read())
# file.close()