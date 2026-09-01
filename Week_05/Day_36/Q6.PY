# CREATE TWO CHILD CLASSES:

class Vehicle():
    def start(self):
        print("Vehicle is starting")

class Car(Vehicle):
    def start(self):
        print("Car is starting")
        super().start()

class Bike(Vehicle):
    def start(self):
        print("Bike is starting")
        super().start()  #calls parent method

car = Car()
bike = Bike()

car.start()  #overrides
bike.start()
