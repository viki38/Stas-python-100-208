#1
num1 = 10
num2 = 20
import random

random.randint(10, 20)
print(random.randint(10, 20))

#2
num1 = 5
num2 = 30
print(random.randrange(5, 30))

#3
import random
num1 = 1.345
num2 = 14.784
random_float = random.uniform(num1, num2)
print(random_float)

#4
import random
num1 = -2
num2 = 10
random_real = random.uniform(num1, num2)
print(random_real)

#5
import random
num1 = 5
num2 = 50
num3 = 4
random_step = random.randrange(num1, num2, num3)
print(random_step)

#6
import random
lst = [1, 2, 3, 4, 5]
random_element = random.choice(lst)
print(random_element)

#7
import random

lst = [1, 2, 3, 4, 5]
random_sample = random.sample(lst, 3)
print(random_sample)  # Например: [2, 5, 1]

#8
import random
lst = [1, 2, 3, 4, 5]
random.shuffle(lst)
print(lst)

#9
import random
lst = [1, 1, 1, 2, 2, 3, 3, 4, 5]
unique_elements = list(set(lst))
random_unique = random.sample(unique_elements, 3)
print(random_unique)

#10
import random

num = 7
random.seed(num)

#11
import random
tlp = (10, 6, 2, 4)
random_from_tuple = random.choice(tlp)
print("Случайное число:", random_from_tuple)
random.seed(random_from_tuple)
