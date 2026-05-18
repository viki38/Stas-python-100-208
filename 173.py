#1
num1 = 16.456
print(round(16.456))

#2
num2 = 21.167
print(round(21.167, 2))

#3
num3 = 3.348
import math

print(math.ceil(3.348))

#4
num4 = 18.565
import math

print(math.floor(18.565))

#5
num5 = 17
import math

sqnum = math.sqrt(17)
res = round(sqnum, 2)
print(res)

#6
num6 = 17
import math

ot = 17 ** (1/3)
res = math.ceil(ot)
print(res)

#7
lst = [3.45, 1.54, 5.76]
rou = [round(x) for x in lst]
print(rou)

#8
lst1 = [1.514, 4.897, 2.657]
lst2 = []
import math
for num in lst1:
    lst2.append(math.floor(num))
print(lst2)
