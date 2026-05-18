#1
tst = {'a', 'b', 'c', 'd', 'e'}
for el in tst:
	if el == 'd':
		continue
	print(el)

#2
tst = [6, 3, -2, 8, -4, 9]
for el in tst:
	if el < 0:
		continue
	print(el)
	
#3
tst = ['a', 'b', 'c', 'd', 'e']
for el in tst:
	if el == 'b':
		continue
	print(el)
	