#1
tst1 = {
    'a': 1,
    'b': 2,
    'c': 3,
    'd': 4,
    'e': 5
}
for item in enumerate(tst1):
    print(item)

#2
tst2 = {
    '1': 11,
    '2': 12,
    '3': 13,
    '4': 14
}
for index, key in enumerate(tst2):
    print(index, key)

#3
tst3 = {
    'x': 10,
    'y': 20,
    'z': 30
}
for key, index in enumerate(tst3):
    print(key, index)
