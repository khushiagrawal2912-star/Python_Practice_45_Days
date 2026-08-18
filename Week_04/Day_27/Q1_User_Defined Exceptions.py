#USER- DEFINED EXCEPTIONS:
#We can create our own exception class.

class InvalidAgeError(Exception):
    pass
age = 15
if age < 18:
    raise InvalidAgeError("Age must be 18 or above.")