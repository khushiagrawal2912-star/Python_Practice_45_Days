#With *args you write one function:
# def add(*numbers):
#     print(numbers)

# add(10,15)
# add(10,15,20)
# add(10,5,20,30,40)
# #one function can handle 100 arguments.

# def students(*x):
#     print(len(x))
# students(10,20,2,4,5)


def counts(*x):
    print(x*2)
counts(10,5,2,4,6)
