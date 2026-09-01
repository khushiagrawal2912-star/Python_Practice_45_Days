# Method Overriding:
 
class Animal:
    def sound(self):
        print("Animal makes a sound")

class Dog(Animal):
    def sound(self):
        print("Dog barks")
obj = Dog()  #inherited 
obj.sound() 
 
# Dog inherited sound() from Animal, but Dog created its own sound() method.
# SO the child's method OVERRIDES the parent's method.