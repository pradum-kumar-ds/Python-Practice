# This id private Attributes
class Account :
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


        
