#ELSE BLOCK

try:
    num = int(input("enter a number:"))
except ValueError:
    print("Invalid Input")
else:
    print("You entered:",num)