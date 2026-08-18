#finally block
try:
    num = int(input("enter a num:"))
    print(10/num)
except ZeroDivisionError:
    print("Cannot divide by zero")
finally:
    print("program Finsihed")