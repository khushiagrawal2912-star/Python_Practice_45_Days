def mul(*numbers):
    result = 1
    for i in numbers:
        result *=i
    print(result)
mul(2,4,6)