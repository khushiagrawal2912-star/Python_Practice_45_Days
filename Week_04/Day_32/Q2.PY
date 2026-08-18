class Teach():
    def teacher(self):
        print("teacher teaches")

class Code():
    def coder(self):
        print("coder writes code")

class Student(Teach , Code):
    pass

obj = Student()
obj.coder()
obj.teacher()
