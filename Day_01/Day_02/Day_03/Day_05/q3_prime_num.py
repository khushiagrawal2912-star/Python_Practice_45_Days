num = int(input("enter a num:"))
isprime = True
for i in range(2,num):
    
    if(num%i==0):
      isprime = False
      print("not prime")
      break
else:
    print("prime num")
