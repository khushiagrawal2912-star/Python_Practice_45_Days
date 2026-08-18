# Create these classes:
# person - student - collegestudent

class person:
    def name(self):
        print("i am khushi")

class student(person):     # inherits person
    def study(self):
        print("I am a first year stu in BSC CS.")

class collegestudent(student): # inherits student
    def attend_class(self):
        print("2 weeks")

obj = collegestudent()    # can also access methods inherited from person.
obj.name()                # person
obj.study()               # student
obj.attend_class()        # collegestudent