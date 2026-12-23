count = 1
while count <= 7 :
    print("pradum kumar")
    count += 1

print(count)

coutomer = 1
while coutomer <= 20 :
    print("hello world")
    coutomer += 1

print(coutomer)

i = 5
while i >= 1 :
    print(i)
    i -= 1

print("loop end")

# Print number from 1 to  100
i = 1
while i <= 100 :
    print(i)
    i += 1

print("loop end") # solve

#p  Print number from 100 to 1

i = 100
while i >= 1 :
    print(i)
    i -= 1

print("loop end")# solve

# print the multiplication of number n.
'''n = int(input("enter your number"))
i = 1 
while i <= 10 :
    print(n * i)
    i += 1'''

print("loop end") # solve

# Print the element of the following list using a loop

num = [1, 4, 9, 16, 25, 36, 49, 81, 100]

idx = 0
while idx < len(num) :
    print(num[idx])
    idx += 1 

# search for a number x in this tuple using loop

num = (1, 4, 9, 16, 25, 36, 49, 81, 100)
x = 36
i = 0
while i < len(num):
    if(num[i] == x):
        print("found idx is on", i)
    i += 1

# break & continue

i = 1
while i <= 5 :
    print(i)
    if(i == 3):
        break
    i += 1

print("loop end")

# continue 
i = 0
while i <= 5 :
    if(i == 4) :
        i += 1
        continue
    print(i)
    i += 1
