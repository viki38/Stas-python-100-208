#1
lst = [
	[
		['q', 'w', 'e'],
		['r', 't', 'y'],
		['u', 'i', 'o'],
	],
	[
		['p', 'a', 's'],
		['d', 'f', 'g'],
		['h', 'j', 'k'],
	],
	[
		['l', 'z', 'x'],
		['c', 'v', 'b'],
		['n', 'm', 'q'],
	],
]
for sub in lst:
	for sub_el in sub:
		for el in sub_el:
			print(el)
			
#2
lst = [
	[
		[1, 3],
		[5, 7],
	],
	[
		[2, 4],
		[6, 8],
	],
]
for sub in lst:
	for sub_el in sub:
		for el in sub_el:
			print(el)