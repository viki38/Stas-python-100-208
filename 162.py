#1
lst = [1, 2, 3, 4, 5]
flag = True

for el in lst:
	if el < 0:
		flag = False
		
print(flag)