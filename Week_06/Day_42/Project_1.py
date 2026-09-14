# Create student Management system :
class Student:
    def __init__(self,name, rollnum, course, marks):
        self.name = name
        self.rollnum = rollnum
        self.course = course
        self.marks = marks
    def display(self):
        print(self.name , self.rollnum , self.course , self.marks)

s1 = Student("khushi agarwal", 26 , "BSC CS" ,9.5)
s1.display()