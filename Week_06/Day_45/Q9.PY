#write a program to find the sum of all numbers greater than 10 in a list:
numbers = [5,12,8,20,15,3]
sum = 0
for i in numbers:
    if i>10:
        sum +=i
print("sum=",sum)