nums = 1,10,6,8,4,3,5,12
total = 0
for num in nums:
    if num%2 ==0:
        print(num)
        total = total+num
print("total =", total)