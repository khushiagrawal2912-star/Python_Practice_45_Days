name = input("enter name:")
count = 0
for letter in name:
    if letter.lower() in "aeiou":
         count+=1
print("Total vowels=",count)

    
