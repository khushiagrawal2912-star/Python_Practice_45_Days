# Create odd numbers and total to calculate odd num.

nums = 1,3,4,6,8,9,11,15,17
total = 0
num = []
num.append(1)
num.append(3)
num.append(4)
num.append(6)
num.append(8)
num.append(9)
num.append(11)
num.append(15)
num.append(17)
print(num)
for i in num:
    if i%2 !=0:
        print(i)
        total +=i
print("total = ",total)
        