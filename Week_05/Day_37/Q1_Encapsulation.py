# ENCAPSULATION.
class students():
    def __init__(self,name ,course, marks):
        self.name = name     #public
        self._course = course #protected
        self.__marks = marks  #private
    def display(self):
        print(self.name,self._course,self.__marks)
s1 = students("khushi" ,"BSC CS" ,9.5)
s1.display()


        