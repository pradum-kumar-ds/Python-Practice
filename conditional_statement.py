age = 21
if(age >= 18):
    print("welcom")
elif(age <= 21):
    print("your're not voter")
elif(age == 18):
    print("welcom your're new voter")

# 2nd
light = "yellow"

if(light == "red"):
    print(light == "stop")
elif(light == "green"):
    print("goo")
elif(light == "yellow"):
    print("wait")
# program of marks 
marks = int(input("enter your marks"))
if(marks == 100):
    gread = "A"
elif(marks >= 90):
    gread = "B"
elif(marks >= 70):
    gread = "C"
elif(marks <= 70):
    gread = "fail"

print("your're gread is :>>", gread)

