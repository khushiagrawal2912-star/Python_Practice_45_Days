# Class Method & Static Method
class student:
    college = "ABC college"

    @classmethod
    def show_college(cls):
        print(cls.college)

    @classmethod
    def change_college(cls,name):
        cls.college = name
student.change_college("ST JHONS college")
student.show_college()
    
    
