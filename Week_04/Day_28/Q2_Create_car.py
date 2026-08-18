class car():
    def __init__(self, brand , model , price  ):
        self.brand = brand
        self.model = model
        self.price = price
    def display(self):
        print(self.brand,self.model,self.price)

s1 = car("Tata Motors","Range Rover",6500000)
s1.display()
        