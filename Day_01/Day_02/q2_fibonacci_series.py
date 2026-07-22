# Add the last two numbers to get the next number
# The next fibonacci number is the sum of the last two num
num = int(input("enter the num:"))
a = 0
b = 1
print("fibonacci Series:")
print(a,end=" ")
print(b,end=" ")
for i in range(num-2):
    next = a+b
    print(next,end=" ")
    a = b
    b = next





