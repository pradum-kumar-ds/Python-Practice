def calc_sum (a, b):
    return a + b

sum = calc_sum (10, 20)
print(sum) 

def don (a, b) :
    return a / b
sum = don (100, 50)
print(sum)

def cal_avg (a, b, c) :
    sum = a + b + c
    avg = sum / 3
    print(avg)
    return avg
cal_avg  (10, 20, 30)

print("pradum kumar", "amar kumar")

# WAP to print the length of a list (list the paramiter)
lis = [1, 3 ,5, 7, 9, 11,]
city = ["mumbai", "banglore", "chennai", "hosur","bihar"]
def print_len(lis):
    print(len(city))

print_len(lis)
print_len(city)

#WAP to print the element of a list in singal line n. (list in the parameter)
city = ["mumbai", "banglore","chennai", "hosur","bihar"]
def print_ele(list_items):
    for item in list_items:
        print(item, end=" ")

print_ele(city)

# WAP to find the factorial of n. (n is the parameter)
def cal_factorial (n):
    fact = 1
    for i in range(1, n + 1) :
        fact *= i
        print(fact)
cal_factorial(5)

# WAP to convert USD to INR
def converter(usd_val):
    inr_val = usd_val * 92
    print(usd_val, "USD", inr_val, "INR")

converter(100)

