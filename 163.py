#!
lst = [2, 4, 6, 8, 10]
for num in lst:
    if num % 2 != 0:
        print("Не все числа чётные")
        break
else:
    print("числа чётные")

#2
tst = 'abcdef'
for char in tst:
    if char == 'd':
        print("Символ 'd' найден")
        break
else:
    print("Символ 'd' не найден")
