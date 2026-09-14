# Raising Exceptions(raise)
age = int(input("enter age:"))
if age<18:
  raise ValueError("Age must be 18 or above")
print("Eligible")

#raise when you want to stop the program because of an invalid condition.
