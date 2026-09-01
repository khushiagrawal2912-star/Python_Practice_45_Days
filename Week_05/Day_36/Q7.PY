class Animal:
    def __init__(self,Dog , Cat, Cow):
           self.Dog = Dog
           self.Cat = Cat
           self.Cow = Cow

    def sound(self):
          print(self.Dog,self.Cat,self.Cow)
s1 = Animal("Dog barks","Cat meows" , "Cow moos")
s1.sound()
          
        