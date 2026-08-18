class student():
    def __init__(self,name , age , course):
        self.name = name
        self.age  = age
        self.course = course
    def display(self):
        print(self.name , self.age , self.course)
s1 = student("khushi", 18 , "BSC CS")
s2 = student("Pallavi",18 , "BSC MC")
s1.display()
s2.display()
