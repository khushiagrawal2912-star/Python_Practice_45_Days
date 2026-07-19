name = 'sonam wangchuk my idol'
print(name.title()) #first letter of every word become capital
print(name.capitalize())
print(name.upper())
print(name.swapcase())  #upper becomes lower and lower becomes upper.
print(name.strip())  #remove spaces
print(name.lstrip()) #remove spaces from left only


code_lan = "python"
print(code_lan.replace("python","c++"))
print(code_lan.find("y"))
print(code_lan.index("y")) #same as find but gives an error if not found
print(code_lan.split())

words = ["my","dream", "abroad" ,"masters"]
print(" ".join(words)) #converts a list into string