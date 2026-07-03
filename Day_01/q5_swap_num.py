a = 10
b = 20
temp = a
a = b
b = temp
print(a)
print(b)

# without third variable
a = 50
b = 40
a,b = b,a
print(a)
print(b)