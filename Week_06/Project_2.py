# Multiple Student class s1,s2,s3
class Student:
    def __init__(self,name, rollnum, course, marks):
        self.name = name
        self.rollnum = rollnum
        self.course = course
        self.marks = marks
    def display(self):
        print(self.name , self.rollnum , self.course , self.marks)

s1 = Student("khushi agarwal", 26 , "BSC CS" ,9.5)
s2 = Student("Coder" ,100 , "BCA"  ,9)
s3 = Student("Rafii" , 90 , "BSC CS" , 8.88)
students = [s1 ,s2 , s3]
for student in students:
    student.display()

