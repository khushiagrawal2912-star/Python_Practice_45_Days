a = int(input("num1:"))
b = int(input("num2:"))
c = int(input("num3:"))
if(a>b)and(a>c):
    print(a,"is largest num")
elif(b>c) and (b>a):
    print(b,"is largest num")
elif(c>a) and (c>b):
    print(c,"is largest num")
else:
    print("triple value is equal")