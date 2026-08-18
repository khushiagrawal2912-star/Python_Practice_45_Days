
class InvalidMarksError(Exception):
    pass
marks = int(input("enter marks:"))

if marks < 0 or marks > 100:
    raise InvalidMarksError("Invalid Marks")
print("Marks are valid")
