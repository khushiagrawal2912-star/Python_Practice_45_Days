# create person used to inheritance:

class Person:
    def name(self):
        print("My name is Coder")

class Student(Person):
    def study(self):
        print("I am studying in BSC CS")

class Teacher(Person):
    def teach(self):
      print("I am teaching")

stu = Student()
teach = Teacher()

stu.name()
stu.study()


teach.name()
teach.teach()
