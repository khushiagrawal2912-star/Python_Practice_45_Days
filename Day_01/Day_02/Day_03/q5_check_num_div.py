n = int(input())
if(n%3==0)and(n%7==0):
    print("Divisible both num")
elif(n%7==0):
    print("Div by 7")
elif(n%3==0):
    print("Div by 3")
else:
    print("Div not both")