# A perfect num is a num whose sum of proper 
# divisors is equal to the num iteself

# is equal to the num
# 6.divisors = 1,2,3
# sum = 1+2+3 = 6

num = int(input())

sum = 0
for i in range (1,num):
    if num%i == 0:
        sum = sum+i

if sum == num:
    print("perfect")
else:
    print("not perfect")


       
