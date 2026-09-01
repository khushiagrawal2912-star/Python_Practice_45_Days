# CREATE SLIGHTLY HARDER:
class Vehicle():
    def start(self):
        print("Vehicle is starting")
class Car(Vehicle):
    def start(self):
        print("car is starting")
        super().start()
car = Car()
car.start()