#!
tst1 = {
    'a': 1,
    'b': 2,
    'c': 3,
    'd': 4,
    'e': 5
}

for key in tst1:
    print(key)

#2
tst2 = {
    2: 'a',
    4: 'b',
    6: 'c',
    8: 'd'
}

for key in tst2:
    if key != 8:
        print(key)

#3
tst3 = {
    '1': 'a',
    '2': 'b',
    '3': 'c',
    '4': 'd'
}
res = tuple(key for key in tst3.keys() if key in ['2', '3', '4'])
print(res)
