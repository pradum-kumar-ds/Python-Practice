#1st qustion 
marks = int(input("Enter your marks: "))

if marks < 0 or marks > 100:
    grade = "Invalid Marks"
elif marks >= 90:
    grade = "Grade A+ (Scholarship Eligible)"
elif marks >= 75 and marks <= 89:
    grade = "Grade A"
elif marks >= 50 and marks <= 74:
    grade = "Grade B"
else:
    grade = "Fail"

print(grade)

# 2nd question 
allowed = ["pradum kumar", "ravi", "syam", "rakesh"]
name = input("enter your name").lower()
if name in allowed :
    print("welcom to data sciencw club!")
elif name == "":
    print("name cannot be empty")
else :
    print("access denied")





