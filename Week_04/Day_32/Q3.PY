# CREATE AN ELECTRICCAR OBJ AND CALL BOTH METHODS.

class Engine():
    def start(self):
        print("Emgine starts")

class Battery:
    def charge(self):
        print("Battery is charging")

class Electriccar(Engine, Battery):
    pass

obj = Electriccar()
obj.charge()
obj.start()