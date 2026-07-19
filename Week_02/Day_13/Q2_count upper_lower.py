name = input()
upper = 0
lower = 0
for ch in name:
  if ch.isupper():
    upper +=1
  elif ch.islower():
    lower +=1
print("uppercase:",upper)
print("lowercase:",lower)

