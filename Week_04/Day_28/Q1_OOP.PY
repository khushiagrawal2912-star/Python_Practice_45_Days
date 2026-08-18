# OOP(Object oriented programming)

class student:
    def __init__(self,name,marks):
        self.name = name
        self.marks= marks
    def display(self):
        print(self.name,self.marks)
s1 = student("coder",85)
s1.display()
print(student)

        
