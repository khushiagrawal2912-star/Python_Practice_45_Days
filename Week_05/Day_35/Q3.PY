# CREATE POLYMORPHISM:
class Animal:
    def sound(self):
        print("Animal makes a sound")

class Cat(Animal):
    def sound(self):
        print("cat meows")
        super().sound()
        

cat = Cat()
cat.sound()    #overridden

