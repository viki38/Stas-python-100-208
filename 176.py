#1
num1 = -8
num2 = -2
result = abs(num1) + abs(num2)
print(result)

#2
lst3 = [-3, 4, -1, 6]
lst4 = []
for num in lst3:
    lst4.append(abs(num))
print(lst4)

#3
lst5 = [-3, 4, -1, 6]
lst6 = list(map(abs, lst5))
print(lst6)
