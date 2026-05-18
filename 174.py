#1
lst = [2, 4, 6, 8]
print(min(lst))

#2
tlp = (-1, 2, -6, 3)
print(min(tlp))

#3
dct = {
	'a': 2,
	'b': 4,
	'c': 5,
	'd': 1
}
print(max(dct))

#4
num = 123456
num_str = str(num)
maxgit1 = max(int(digit) for digit in num_str)
mingit1 = min(int(digit) for digit in num_str)
print(maxgit1)
print(mingit1)