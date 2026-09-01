# Create an Employee class:
class Employee:
  company = "Techcorp"

  @classmethod
  def show_company(cls):
      print(cls.company)

  @classmethod
  def change_company(cls,name):
      cls.company = name

Employee.change_company("Abroad Techcorp")
Employee.show_company()

  @staticmethod
  def salary