def strong_num(num):
    original = num
    total = 0
    while (num>0):
        digit = num%10
        fact = 1
        for i in range(1,digit+1):
         total = total+fact
         num = num//10
    if total == original:
       return "Strong num"
    else:
       return "not strong num"
result = strong_num(145)
print(result)

