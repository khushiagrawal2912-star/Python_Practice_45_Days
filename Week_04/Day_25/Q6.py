#Take two numbers as input, divide the first by the second, and handle both:

try:
   a = int(input())
   b = int(input())
   print(a/b)
except ZeroDivisionError:
   print("can't divide by zero")
except ValueError:
    print("value error")
