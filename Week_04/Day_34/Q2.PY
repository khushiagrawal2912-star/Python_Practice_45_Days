
class Person:
    def introduce(self):
        print("I am a coder")

class Student(Person):
    def study(self):
        print("I am a BSC CS Student")

class Employee(Person):
    def work(self):
        print("I am working in Amazone")

class Manager(Employee):
    def manage(self):
        print("I manage the team")

stu = Student()
empl = Employee()
man = Manager()

stu.introduce()
stu.study()
empl.work()
man.manage()