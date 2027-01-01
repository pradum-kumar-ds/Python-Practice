# This id private Attributes
'''class Account :
    def __init__(self, acc_no, acc_pass):
        self.acc_no = acc_no
        self.acc_pass = acc_pass

    def reset_pass(self):
        print(self.__acc_pass) #This is private Attributes

acc1 = Account("1233", "abcdef")
print(acc1.reset_pass())

# inheritance 

class Car :
    color = "black"
    @staticmethod

    def start():
        print("car stated..")

    @staticmethod
    def stap():
        print("car stopprd")


class Toytacar(Car):
    def __init__(self,name):
        self.name = name

car1 = Toytacar("fortunar")
car2 = Toytacar("prius")
print(car1.color)

class A :
    varA = "welcom pradum "

class B :
    varB = "welcome to the class"

class C(A, B) :
    varC = "your cgpa is 9.86"

c1 = C()

print(c1.varA)
print(c1.varB)
print(c1.varC)
# super method

class Car :
    def __init__(self, type):
        self.type = type

    @staticmethod

    def start ():
        print("car start")

    @staticmethod

    def stop():
        print(" car stopped")


class ToytaCar(Car):
    def __init__(self,name, type):
        super().__init__(type)
        self.name = name
        super().stop()


c1 = ToytaCar("The car name is:>>  prius", "This is type of car :>> electric")

print(c1.type)
print(c1.name)
print(c1.start)

# class method

class Porson :
    name = "anonymous"
    
    @classmethod
    def changename(cla, name):
        Porson.name = name

p1 = Porson()
p1.changename("pradum kumar")
print(p1.name)
print(Porson.name)

class Studant :
    def __init__(self, phy, chem, math):
        self.phy = phy
        self.chem = chem
        self.math = math
        self.percentage = str((self.phy + self.chem + self.math) / 3) + "%"

    @property
    def percantage(self):
        return str((self.phy + self.chem + self.math) / 3)

    

stu1= Studant(100, 97, 99)
print(stu1.percentage)'''

#  polymorphim :>> ( dunder function)

class Complex :
    def __init__(self, real, img):
        self.real = real
        self.img = img

    def showNumber(self):
        print(self.real,  "i + ", self.img, "j")

    def __add__(self, num2):
        newReal = self.real + num2.real
        newImg = self.img + num2.img
        return complex (newReal, newImg)

    def __sub__(self, num2):
        newReal = self.real - num2.real
        newImg = self.img - num2.img
        return Complex(newReal, newImg)

    

num1 = Complex(1, 3)
num1.showNumber()

num2  = Complex(15, 24)
num2.showNumber()

num3 = num1 - num2
num3.showNumber


         
    









