#write a program to find the second largest num in a list.

numbers = [10,25,7,40,30]
largest = numbers[0]
second_largest = numbers[0]
for i in numbers:
    if i>largest:
        second_largest = largest
        largest = i 
    elif i>second_largest and i != largest:
         second_largest = i
         print("second largest",largest)
print(largest)
print("second largest",second_largest)
    