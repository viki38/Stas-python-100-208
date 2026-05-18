dct3 = {
	'x': 1,
	'y': 2,
	'z': 3
}
res3 = list(dct3.values())
print(res3)


dct1 = {
	'a': 1,
	'b': 2,
	'c': 3
}

dct2 = {
	1: 'a',
	2: 'b',
	3: 'c'
}
dct1.update(dct2)
res = list(dct1.values())
print(res)