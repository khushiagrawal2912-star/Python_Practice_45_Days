# **Kwargs is collects keyword arguments instead of positional arguments
#Stored as a dictionary

def students(**details):
    return details
result = students(name = "khushi",age = 18,price = 1000)
print(result)