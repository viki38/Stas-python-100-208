while True:
    name = input('Введите ваше имя: ')
    if len(name) > 6:
        print('Имя слишком длинное!')
        break
    else:
        print(f'Привет, {name}!')
