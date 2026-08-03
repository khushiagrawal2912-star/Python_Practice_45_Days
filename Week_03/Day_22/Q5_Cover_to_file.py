file = open("Week_03/Day_22/Student.txt","r")
data = file.readlines()
print(data)
file.close()


file = open("Week_03/Day_22/Student.txt","r")
data = file.readlines()
for line in data:
    print(line)
file.close()