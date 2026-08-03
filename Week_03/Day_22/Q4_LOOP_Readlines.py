file = open("Week_03/Day_22/fruits.txt","r")
data = file.readlines()
for line in data:
    print(line)
file.close()