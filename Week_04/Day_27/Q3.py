#Write a program that raises an exception if a num is negative.

num = int(input("enter a num:"))
if num<0:
    raise ValueError(" num is less than zero")
print("num is positive or Zero.")