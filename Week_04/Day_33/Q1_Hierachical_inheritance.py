# one parent class - multiple child classes.

class Animal:
    def eat(self):
        print("Animal eats")

class Dog(Animal):
    def bark(self):
        print("Dog barks")

class Cat(Animal):
    def meow(self):
        print("Cat meows")

dog = Dog()               #inherit
cat = Cat()               #inherit

dog.eat()
dog.bark()

cat.eat()
cat.meow()