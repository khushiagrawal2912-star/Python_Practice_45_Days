# palindrome means: backward = forward
name = input("enter name:")
rev = ""
for char in name:
    rev = char+rev
if rev == name:
        print("name is palindrome")
else:
       print("name is not palindrome")