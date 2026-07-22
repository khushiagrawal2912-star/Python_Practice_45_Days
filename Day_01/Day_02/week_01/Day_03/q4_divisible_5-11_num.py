num = int(input())
if(num%5==0)and(num%11==0):
     print("Divisible by both num")
elif(num%11==0):
    print("Divisible by 11")
elif(num%5==0):
    print("Divisible by 5")
else:
    print("Divisble not both num")