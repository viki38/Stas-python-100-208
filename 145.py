#1
number = 10
if number % 2 == 0:
    print('чётное')
else:
    print('нечётное')

#2
text = "apple"

if 'a' in text:
    text = text.replace('a', '!')
    print(text)

#3
email = input("Введите email: ")

while '@' not in email:
    print("email должен с символом @")
    email = input("Введите email повторно: ")

print("Email корректен:", email)

#4
name = "Станислав"

if len(name) < 3:
    print("Имя слишком короткое")
elif 3 <= len(name) <= 20:
    print("Имя корректно")
else:
    print("Имя длинное сократите до 20 символов")

#5
passw = input("Введите пароль: ")

if not passw:
    print("Пароль не может быть пустым")
elif len(passw) < 6:
    print("Пароль слишком короткий (минимум 6 символов)")
elif len(passw) > 14:
    print("Пароль слишком длинный (максимум 14 символов)")
else:
    print("Пароль корректен")

#6
tst = 'abcdef'

print('string is too long' if len(tst) > 20 else 'string is too short')
