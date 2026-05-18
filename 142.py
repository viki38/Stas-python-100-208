#1
num = 2
match num:
    case 1:
        print("Зима")
    case 2:
        print("Весна")
    case 3:
        print("Лето")
    case 4:
        print("Осень")
    case _:
        print("Неверный номер пары года. Должно быть 1, 2, 3 или 4.")

#2
num = 7
match num:
    case 12 | 1 | 2:
        print("Зима")
    case 3 | 4 | 5:
        print("Весна")
    case 6 | 7 | 8:
        print("Лето")
    case 9 | 10 | 11:
        print("Осень")
    case _:
        print("Ошибка: номер месяца должен быть от 1 до 12.")
