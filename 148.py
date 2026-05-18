#1
tst = {-2, 1, 3, -5, 4, -8}
for el in tst:
    if el > 0:
        print(el)

#2
tst = [7, 1, 2, 5, 3, 9]
res = []
for el in tst:
    if 2 < el < 5:
        res.append(el)
print(res)

#3
tst = (1, 2, 3, 4, 5, 6, 7)
res = 0
for el in tst:
    if el % 2 == 0:
        res += el
print(res)

#4
tst = 1234567
res = []
for di_ch in str(tst):
    di = int(di_ch)
    if di % 2 != 0:
        res.append(di)
print(res)