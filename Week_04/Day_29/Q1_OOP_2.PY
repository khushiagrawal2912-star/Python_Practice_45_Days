class student():
    college = "ST JHONS AGRA"
    def __init__(self,name, age):
        self.name    =    name
        self.age     =     age
        
    def display(self):
        print(self.name , self.age)
s1 = student("coder" , 18)
s2 = student("spotify" , 19)
print(s1.college)
print(s2.college)
s1.display()
s2.display()
