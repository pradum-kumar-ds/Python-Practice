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


