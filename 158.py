#1
tst1 = [1, 3, 5]
tst2 = [2, 4, 6]

for el in zip(tst1, tst2):
    print(el)

#2
tst3 = ['a', 'b', 'c']
tst4 = ['d', 'e', 'f']

res3 = []
for i, (char3, char4) in enumerate(zip(tst3, tst4), start=1):
    res3.append(char3)
    res3.append(str(i))

print(res3)

#3
tst5 = [11, 12, 13, 14]
tst6 = [21, 22, 23, 24]
tst7 = [31, 32, 33, 34]

res4 = []
for a, b, c in zip(tst5, tst6, tst7):
    res4.append(a + b + c)

print(res4)
