# CREATE VEHICLE:

class Vehicle:
    def start(self):
        print("Vehicle starts")

class Car(Vehicle):
    def drive(self):
        print("Car is driving")

class Bike(Vehicle):
    def ride(self):
        print("Bike is riding")

car = Car()
bike = Bike()

car.start()   # inherited from Vehicle
car.drive()  

bike.start()  #inherited from Vehicle
bike.ride()
