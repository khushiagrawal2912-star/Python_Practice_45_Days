# write a program to count the frequency of each element in a list.
numbers = [2,3,2,5,3,2]
count ={}
for i in numbers:
    if i in count:
        count[i] +=1
    else:
        count[i] = 1
print(count)