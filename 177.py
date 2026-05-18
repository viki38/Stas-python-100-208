#1
lst = [1, 2, 3, 4, 5]
sum_result = sum(lst)
print(sum_result)

#2
import math
st = {2.3, 4, 7.8}
sum_res = math.fsum(st)
print(sum_res)

#3
import random
import math
num1 = 2
num2 = 15
random_num = random.randint(num1, num2)
factorial_res = math.factorial(random_num)
print(f"число: {random_num}")
print(f"Факториал: {factorial_res}")

#4
lst4 = [1, 2, 3, 4, 5]
aver = sum(lst4) / len(lst4)
print(aver)
