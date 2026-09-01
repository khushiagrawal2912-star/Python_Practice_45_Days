class Animal:                   # Parent class
    def sound(self):
        print("Animal makes a sound")
class Dog(Animal):
    def sound(self):
        print("Dog barks")
        super().sound()
        

dog = Dog()     
         #child classes
dog.sound()              #overidden