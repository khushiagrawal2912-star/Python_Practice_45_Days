#Create these classes:
class Animal:                   # Parent class
    def sound(self):
        print("Animal makes a sound")
class Dog(Animal):
    def sound(self):
        print("Dog barks")
class Cat(Animal):
    def sound(self):
        print("Cat meows")
        super.sound()

dog = Dog()              #child classes
cat = Cat()              #child classes

dog.sound()              #overidden
cat.sound()