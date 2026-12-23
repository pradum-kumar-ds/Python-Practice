'''seq = range(5)
for i in seq :
    print(i)
print("loop end")
# 2nd method

for i in range(1, 5) : #range (start stop)
    print(i)

for i in range(2, 10, 2):
    print(i)
print("loop end")

for i in range(1, 101, 2):
    print(i)
print("loop end") #odd number

# question :>>>
# print number from 1 to 100
for i in range(1, 101) :
    print(i)
print("Loop End")

# print number from 100 to 1
for i in range(100, 0, -1):
    print(i)

# print the multiplication of a number n.

n = int(input("enterr your number"))

for i in range(1, 11) :
    print(i*n) # solved
# Pass statement
for i in range(10):
    pass  # Output is :>>>> null

# WAP to find the sum of first n number 
n = 5
sum = 0
for i in range(1, n+1) :
    sum += i
print("total sum", sum)'''

# WAP to find the factorial of first n number.(using for)

n = 5
fact = 1
i = 1
for i in range(1, n+1) :
    fact *= i

print(fact)
    




