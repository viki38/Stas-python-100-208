#1
lst = []
for i in range(3):
	sub_lst = []
	for j in range(1, 4):
		sub_lst.append(j)
	lst.append(sub_lst)
print(lst)

#2
lst1 = []
lst2 = ['a', 'b', 'c']
for i in range(2):
    sub_lst = []
    for elem in lst2:
        sub_lst.append(elem)
    lst1.append(sub_lst)
print(lst1)
