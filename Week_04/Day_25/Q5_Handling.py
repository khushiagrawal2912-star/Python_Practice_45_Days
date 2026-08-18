numbers = [10,5,3,15,20]
try:
    print(numbers[6])
except IndexError:
    print("invalid list index")
