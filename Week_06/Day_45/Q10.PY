# write a progrma to find the smallest number in a list:
numbers = [25,8,15,3,219]
smallest = numbers[0]
for i in numbers:
    if i<smallest:
        smallest = i
print("smallest num=",smallest)
