#MULTIPLE INHERITANCE:
#multiple inheritance means a singal child class inherits from
#more than one parent class.

class Father:
    def car(self):
        print("Father has a car")

class Mother:
    def house(self):
        print("Mother has a house")

class child(Father,Mother):
    pass
obj = child()  #inherits

obj.car()
obj.house()
