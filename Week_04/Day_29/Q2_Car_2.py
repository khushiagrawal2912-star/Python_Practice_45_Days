class car():
    wheels = 4
    def __init__(self,brand , model ):
        self.brand = brand
        self.model = model
    def display(self):
        print(self.brand , self.model)
s1 = car("MARUTI" , "THAR")
print(s1.wheels)
s1.display()