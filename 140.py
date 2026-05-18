#1
tst1 = 5
tst2 = 8
if tst1 > tst2:
    print('tst1 больше tst2')
elif tst2 > tst1:
    print('tst2 больше tst1')
else:
    print('tst1 и tst2 равны')

#2
age = 25

if 10 < age < 18:
    print('от 11 до 17')
elif 18 <= age <= 60:
    print('от 18 до 60')
else:
    print('Возраст не попадает')

#3
day = 22
if 1 <= day <= 10:
    print('Первая')
elif 11 <= day <= 20:
    print('Вторая')
elif 21 <= day <= 31:
    print('Третья')
else:
    print('Некорректное значение(должно быть от 1 до 31)')
