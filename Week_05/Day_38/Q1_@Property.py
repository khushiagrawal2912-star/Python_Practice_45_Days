# @PROPERTY :
# create a student class with

class student:
    def __init__(self,name , course , marks):
        self.name = name
        self._course = course
        self.__marks = marks
    @property
    def course(self):
        return self._course
    @course.setter
    def course(self,course):
        if course =="":
            print("invalid course")
        else:
          self._course = course
s1 = student("Coderr" ,"AI Generation",98.99)
print(s1.course)       #getter
s1.course = ""
print(s1.course)
