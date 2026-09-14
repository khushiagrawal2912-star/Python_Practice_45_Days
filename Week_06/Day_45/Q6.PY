# write a program to count vowels and consonants in a string:

text = "documentation"
vowel_count = 0
consonants_count = 0
for i in text:
    if i in "aeiou":
        vowel_count+=1
        print(i)
    else:
        consonants_count += 1
        print(i)
print("vowel_count=", vowel_count)
print("consonants_count=",consonants_count)
