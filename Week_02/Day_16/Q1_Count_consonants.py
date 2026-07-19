name = input()
count = 0
for letter in name:
    if letter.isalpha()and letter.lower() not in"aeiou":
     count+=1
print("total consonants=",count)

    
