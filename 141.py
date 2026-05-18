month = 7

if 1 <= month <= 12:
    if month in [12, 1, 2]:
        print("Зима")
    elif month in [3, 4, 5]:
        print("Весна")
    elif month in [6, 7, 8]:
        print("Лето")
    else:
        print("Осень")
else:
    print("Ошибка: номер месяца должен быть от 1 до 12")
