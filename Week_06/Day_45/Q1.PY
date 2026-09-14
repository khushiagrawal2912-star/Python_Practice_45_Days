# write a program to calculate the sum of even and odd numbers in a list.


numbers = [10,15,20,7 ,8,13]
even_total = 0
odd_total = 0
for i in numbers:
    if i%2==0:
        print("even =",i)
        even_total +=i
    else:
        print("odd =",i)
        odd_total +=i
        
print("Total even =",even_total)
print("Total odd =",odd_total)
