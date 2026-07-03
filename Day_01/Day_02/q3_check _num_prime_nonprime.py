n = int(input("enter a num:"))
isprime = True
for i in range(2,n-1):
    
    if(n%i==0):
        isprime = False
        print("non prime")
        break
else:
   print("prime")
     
