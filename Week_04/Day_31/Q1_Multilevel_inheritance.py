# Grandparent - parent - child
# that means one class inherits from another
# class, and a third class inherits from that second class.

class Grandparent:
    def house(self):
        print("Grandparent has a house")

class parent(Grandparent):
    def car(self):
        print("parents has a car")

class child(parent):
    def bike(self):
        print("child has a bike")

obj = child()
obj.house()
obj.car()
obj.bike()