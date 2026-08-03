# "A default argument is a parameter that stores a default value and uses it when no argument is passed"
# name = "HP" is default argument

def laptop(name = "HP"):
    return"MY laptop name is "+name
print(laptop())
print(laptop("HP Elitebook"))


def Collage(name = "course"):
    return"I study in "+name
print(Collage())
print(Collage("BSC Computer Science.."))


