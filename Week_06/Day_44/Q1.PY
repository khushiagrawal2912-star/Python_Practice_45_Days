nums = 2,3,6,8,5
total = 0
num = []
num.append(2)
num.append(3)
num.append(6)
num.append(8)
num.append(5)
print(num)
for i in num:
    if i%2 == 0:
        print(i)
        total = total+i
print("total:",total)
    
    