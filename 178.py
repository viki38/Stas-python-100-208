#1
num1 = 10
num2 = 45
rem = num2 % num1
print(rem)

#2
num3 = 12.4
num4 = 30
import math
rema = math.fmod(num4, num3)
print(rema)

#3
num5 = 5
num6 = 3
res = divmod(num5, num6)
print(res)

#4
num = 2.34
import math
fractional, integer = math.modf(num)
print((fractional, integer))

#5
num = 4.8
import math
fractional, integer = math.modf(num)
res_list = [fractional, integer]
print(res_list)
