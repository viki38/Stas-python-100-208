dct1 = {
	'x': '1',
	'y': '2',
	'z': '3'
}
print(dct1)


dct2 = {
	'1': 12,
	'2': 24,
	'3': 36
}

dct3 = {
	'a': '3',
	'b': '6',
	'c': '9'
}
dct2.update(dct3)
dct3.clear()
print(dct2)
