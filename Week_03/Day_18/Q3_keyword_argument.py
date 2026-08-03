# Positional = position(order)matters.
# keyword = parameter name matters.

def student(name,age):
    return(name,age)

result = student(name = "I am khushi agarwal" "\n", age="I am 18 years old")
print(result)


def movie(name,release):
    print("Movie name:=",name)
    print("Release=",release)
movie(name = "Blueward",release = "July")  #Keyword argument 
movie("Blueward","july")  #positional arguments

