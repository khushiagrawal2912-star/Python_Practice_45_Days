
name = input()
lower = 0
upper = 0
for ch in name:
   if ch.isupper():  #is check for true /false.
      upper+=1

   elif ch.islower():
      lower+=1
print("lower case=",lower)
print("upper case=",upper)