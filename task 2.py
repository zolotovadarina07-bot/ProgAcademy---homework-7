list1 = []
list2 = []
for i in range(1, 101):
    if i % 3 == 0:
        list1.append(i)
    if i % 5 == 0:
        list2.append(i)
set1 = set(list1)
set2 = set(list2)
result = list(set1&set2)
print(result)