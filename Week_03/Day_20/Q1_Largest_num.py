def largest(*numbers):
    largest = numbers[0]
    largest = 0
    
    for i in numbers:
        if i>largest:
            largest=i
    print(largest)
largest(20,5,10,25,26,33,23)