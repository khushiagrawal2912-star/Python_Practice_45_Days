class students():
    def __init__(self,name ,course, marks):
        self.name = name
        self._course = course
        self.__marks = marks
    def display(self):
        print(self.name,self._course,self.__marks)
s1 = students("khushi" ,"BSC CS" ,"9.5")
s1.display()