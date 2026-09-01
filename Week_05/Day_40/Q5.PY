# Create an Employee class:
class Employee:
    company = "Techcorp"

    @classmethod
    def show_company(cls):
       print(cls.company)
    @classmethod
    def change_company(cls,name):
     cls.company = name

    @staticmethod
    def is_valid_salary(salary):
       if salary>0:
         return "valid salary"
       else:
          return "invalid salary"
    

Employee.change_company("Abroad Techcorp")
Employee.show_company()
print(Employee.is_valid_salary(500000000))
print(Employee.is_valid_salary(-100))
