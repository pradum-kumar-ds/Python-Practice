'''num = [9, 8, 7, 6, 5, 4, 5]

for val in num :
    print(val)
else:
    print("THE END")

val = ("pradum kumar")
for num in val :
    if(num == "p"):
        print("found 0")
        break
    print(num)'''

# question 1
# print the element of the following list using a loop
'''num = [1, 4, 6, 8, 7, 8, 9]
for el in num :
    print(el) '''

# search for number x in this tuple using loop

val = [1, 4, 16, 25, 36, 49, 81, 100]

x = 36
idx = 0
for el in val :
    if(el == x) :
        print("found the number",idx)
        break
    idx += 1
print("end loop")
    