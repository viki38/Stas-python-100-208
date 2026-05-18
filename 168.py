#1
lst1 = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
for row in lst1:
    for el in row:
        print(el)

#2
lst2 = [
    [2, 4, 6],
    [3, 5, 7],
    [9, 12, 15]
]
tot_sum = 0
for row in lst2:
    for el in row:
        tot_sum += el
print(tot_sum)

#3
lst3 = [
    ['a', 'b', 'c'],
    ['d', 'e', 'f'],
    ['g', 'h', 'i']
]
res = ""
for row in lst3:
    for el in row:
        res += el
print(res)
