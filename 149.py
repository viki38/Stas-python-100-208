#1
tst = {1, 3, 6, 7, -9, 12}
for el in tst:
    print(el)
    if el < 0:
        break

#2
tst = [7, 1, 2, 5, 0, 3, 9]
res = 0
for el in tst:
    if el == 0:
        break
    res += el
print(res)

#3
tst = 897654
res = []

for di_ch in str(tst):
    di = int(di_ch)
    res.append(di)
    if di == 6:
        break
print(res)
