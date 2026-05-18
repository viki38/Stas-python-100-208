#1
lst1 = [
	{
		'a': 1,
		'b': 2,
		'c': 3
	},
	{
		'a': 4,
		'b': 5,
		'c': 6
	},
	{
		'a': 7,
		'b': 8,
		'c': 9,
	},
]
sub_el = 0
for sub in lst1:
	for value in sub.values():
		sub_el += value
		print(sub_el)
		
#2
lst2 = [
    {
        'a': 1,
        'b': 2,
        'c': 3
    },
    {
        'a': 4,
        'b': 5,
        'c': 6
    },
    {
        'a': 7, 
        'b': 8,
        'c': 9
    },
]

for sub in lst2:
    for key, value in sub.items():
        print(f"'{key}' {value}")
