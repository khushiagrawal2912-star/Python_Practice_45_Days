class students():
    def __init__(self,name ,course, marks):
        self.name = name     #public
        self._course = course #protected
        self.__marks = marks  #private
    def get_marks(self):
        return self.__marks
    def set_marks(self,marks):     #update marks value
        self.__marks = marks
s1 = students("khushi" , "BSC CS" ,9.8)
print(s1.get_marks())
s1.set_marks(9.9)
print(s1.get_marks())


