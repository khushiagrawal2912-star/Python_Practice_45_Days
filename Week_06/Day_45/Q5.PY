# write a program to find the common elements in two list:
list1 = [1,2,3,4,5]
list2 = [3,4,5,6,7]
common = []
for i in list1:
    if i in list2:
        common.append(i)
print(common)
