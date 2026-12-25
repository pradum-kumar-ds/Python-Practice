
def fact(n):
    if(n == 1 or n == 0):
        return 1
    return fact(n - 1) * n

print(fact(5))

# write a recursivn to calculate the sum of firt n nutural number
def calc_sum(n):
    if (n == -1):
        return
    print(n)
    calc_sum(n-1)

calc_sum(5)

# write a recursive function ton print all element in a list.

def print_list (list, idx=0):
    if(idx == len(list)):
        return
    print(list[idx])
    print_list(list, idx+1)

name = ["pradum", "amar", "ram", "kishor"]

print_list(name)
