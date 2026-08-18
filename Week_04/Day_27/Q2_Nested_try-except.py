# Nested try-except
# A try-except block can be placed inside another try block.

try:
    try:
        print(10/0)
    except ZeroDivisionError:
        print("Inner exception handled")
except:
    print("Outer exception handled")