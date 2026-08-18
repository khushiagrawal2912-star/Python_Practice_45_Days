# create a class office:
# company - Employee - Developer

class Company():
    def company_name(self):
        print("I want to work at Google company")
class Employee(Company):
    def employee_id(self):
        print("My employee ID will be 102")

class Developer(Employee):
    def developer_coding(self):
        print("I will write python code")

obj = Developer()
obj.company_name()
obj.employee_id()
obj.developer_coding()