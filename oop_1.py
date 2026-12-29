class Studant:
    name = "pradum kumar"

s = Studant()
print("name of studant:>>", s.name)

class Car:
    color = "red"
    brend = "BMW"

car1 = Car()
print("this is color of car :>>", car1.color)
print("this is breand of car:>>", car1.brend)

class car:
    def __init__(self,color, brend,modal=None):
        self.color = color
        self.brend = brend
        self.modal = modal

car1 = car("This is blue","BMW")
car2 = car("This is black", "thar")
car3 = car("This is black", "BMW")
car4 = car("The 23 white", "BMW", "Tthe modal 2023 modal")
print(car1.color, car1.brend, car1.modal)
print(car2.color, car2.brend, car2.modal)
print(car3.color, car3.brend, car3.modal)
print(car4.color, car4.brend, car4.modal)

class Studant:
    def __init__(self,name,age):
        self.name = name
        self.age = age

s1 = Studant("pradum kumar", 21)
s2 = Studant("Amar kumar", 21)
print("Name", s1.name)
print("The age is", s1.age)

class Studant:
    collage_name = "jj engineering collage"
    def __init__(self,name,rollnum,age):
        self.name = name
        self.rollnum = rollnum
        self.age = age

s1 = Studant("Pradum kumar", 312, 21)
s2 = Studant("Amar kumar",222, 20)
print("The collage name is :>>", s1.collage_name)
print("The name of studant :>>", s1.name,)
print("The age of studant :>>", s1.age)
print("The rool number studant :>>", s1.rollnum)


print("This is 2nd studant ")


print("The collage name is :>>", s2.collage_name)
print("The name of studant :>>", s2.name,)
print("The age of studant :>>", s2.age)
print("The rool number studant :>>", s2.rollnum)

class Studant :
    def __init__(self, name):
        self.name = name

    def hello(self):
        print("hello", self.name)

s1 = Studant("pradum kumar")
s1.hello()

# WAP create studant class that take name & 3 subjects as arguments in constructor then print a method to print the avg
class Studant :
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
    def get_avg(self):
        sum = 0
        for val in self.marks:
            sum += val
        print("hii", self.marks, "your avg score is",  sum / 3)

s1 = Studant("pradum kumar", [99, 98, 98])
s1.get_avg () # solved
print(s1.name)

# creat Account class with 2 attributes balance & account no. creat method for debit, credit &print the balance

class Account:
    def __init__(self, account, balance):
        self.account = account
        self.balance = balance

    def debit(self, ammount):
        self.balance -= ammount
        print("Rs,", ammount, "was debited")
        print("total balance", self.get_balance())

    def credit(self,ammount):
        self.balance += ammount
        print("Rs", ammount, "was credited")
        print("total balance :>>",  self.get_balance())

    def get_balance(self):
        return self.balance



acc1 = Account(459800004576886, 13000)
acc1.debit(1000)
acc1.credit(500)
acc1.credit(40000)
