# CREATE DEVICE: 

class Device:
    def power_on(self):
        print("Device is on")

class Laptop(Device):
    def code(self):
        print("Laptop is used for coding")

class Phone(Device):
    def call(self):
        print("phone is calling")

lap = Laptop()
pho = Phone()

lap.power_on()
lap.code()

pho.power_on()
pho.call()

