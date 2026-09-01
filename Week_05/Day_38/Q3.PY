#Create a product class with:

class Product:
    def __init__(self,name , price ):
        self.name = name              #product attribute
        self.__price = price          #Product attribute

    @property                         #Getter
    def price(self):
        return self.__price

    @price.setter                    #setter
    def price(self,price):
        if price>0:                  #Validation
         self.__price = price
        else:
            print("invalid value")
s1 = Product("Spotifyy",25000)
print(s1.price)
s1.price = 300000     #Setter automatically called
print(s1.price)
    