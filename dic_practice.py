'''dictinory = {
    "cat" : "a small animal",
    "table" : ["a piece of furniture", "list of fact & fingure"]
}
print(dictinory)
# You are give a list of subject for studant assume one classroom is required for 1 subject. 
# Hoe many classrooms are needed by all studant. 

subject = {"python", "Java", "python", "C++", "Javascript", "java", "python", "java", "C++", "C"}
print(type(subject))
print(subject)
print(len(subject))'''

#WAP to enter maeks of 3 subject from the user and store them dictionary start with an ampt dictinary
# & add one by one use  subject name as key & marks as value. 

marks = {}
x = int(input("enter your phy :"))
marks.update({"phy" : x})


x = int(input("enter your maths:"))
marks.update({"maths" : x})


x = int(input("enter your che :"))
marks.update({"che" : x})


x = int(input("enter your dsa :"))
marks.update({"dsa" : x})

print(marks)

