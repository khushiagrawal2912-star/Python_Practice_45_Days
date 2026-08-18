# Takes two numbers as input.
# Uses a nested try-except block
try:
   a = int(input())
   b = int(input())

   try:
        print(a/b)
   except ZeroDivisionError:
    print("cannot divide by zero")
except ValueError:
        print("please enter a valid num")
