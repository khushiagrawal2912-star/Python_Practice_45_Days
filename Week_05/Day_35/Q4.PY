# Method Overriding + super()
# Create a parent class Employee:
 

class Employee:
    def work(self):
        print("Employee is working")

class Manager(Employee):
    def work(self):
        print("Manager is managing the team")
        super().work()  # calls parent's method

manager = Manager()
manager.work()      #method overriding