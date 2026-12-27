# read file
f = open("amar_pradum", "r")
data = f.read()
print(data)
print(type(data))
f.close()
# read line in fili
f = open("amar_pradum", "r")
line = f.readline()
line2 = f.readline()
print(line)
print(line2)
f.close ()
# write file
f = open("amar_pradum", "w")
data = f.write("i'am from bihar (ara) and jagjiwan colleg studant")
print(data)
f.close()

# write file

f = open("amar_pradum", "w")
data = f.write("pradum_kumar")
print(data)
f.close()

# append file

f = open("amar_pradum", "a")
data = f.write("i am from indian in bihar in ara")
print(data)
f.close() # close file





