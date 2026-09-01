# create a real world class:

class Employee:
    def work(self):
        print("Employee is working")
class Manager(Employee):
    def work(self):
        print("Manager is managing the team")
        super().work()

man = Manager()
man.work()