# Create a class Vehicle with:

class Car():
    color = "White"
    def drive(self):
        print("car is driving")

class Stop(Car):
    def stop(self):
        print("car is stop")

class ToyotaCar(Car):
    def __init__(self,name):
        self.name = name

Car1 = ToyotaCar("fortuner")
Car2 = ToyotaCar("prius")
print(Car.color)
print(Car1.drive())
print(Car2.drive())
        
