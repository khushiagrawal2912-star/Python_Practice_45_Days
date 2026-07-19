def reverse_string(name):
    result = ""
    for ch in name:
        result = ch+result
    return result
result = reverse_string("khushi")
print(result)


name = "khushi agarwal"
print(name[::-1])

name = input()
original = name
result = ""
for ch in name:
    result = ch+result
if original == result:
    print("palindrome")
else:
    print("not palindrome")

