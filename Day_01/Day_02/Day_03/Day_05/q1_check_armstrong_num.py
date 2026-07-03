# an armstrong num is a num that is equal to the 
# sum of the powers of its digits

num = int(input())
sum = original
sum = 0

while(num>0):
    digit = num%10
    sum = sum+digit**3
    num = num//10 
    
if sum == original:
        print("value is armstrong")
else:
        print("not armstrong")


