# you can create your own exception class.
class NegativeNumberError(Exception):
    pass
num = int(input("enter a num:"))

if num<0:
    raise NegativeNumberError("Negative num are not allowed.")
print("Valid Number")