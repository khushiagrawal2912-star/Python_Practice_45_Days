# palindrome means a word , num ,or sequences that remains the same when
# read backward.

# n = 1212
# original = n
# reversed =0
# while n>0:
#     digit = n % 10
#     reversed = reversed*10+digit
#     n = n//10
# if original == reversed:
#     print("palindrome")
# else:
#     print("not palindrome")


name = "madam"
rev = ""
for char in name:
    rev = char+rev
if rev == name:
    print("palindrome")
else:
    print("not palindrome")

