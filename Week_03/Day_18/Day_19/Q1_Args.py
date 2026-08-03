# Sometimes we don't know how many argument the user will pass
# def add(a,b):
#     return a+b
# result = add(5,4)
# print(result)


def add(a,b,c):
    return a+b+c
result = add(10,5,10)
print(result)

# def function_name(*args): #args collect all positional arguments into a tuple
#     return(10,20,30)







# def add(*numbers):
#     total = 0
#     for i in numbers:
#         total+=1
#     return total
# print(add(10,20))
# print(add(10,20,30))