#1
def print_info(name, surname, course):
    print("Имя: {name.capitalize()}")
    print("Фамилия: {surname.upper()}")
    print("Курс: {course}")
print_info("Stas", "Mongush", 18)

#2
def rec_area(length, width):
    return length * width
area = rec_area(5, 3)
print(f"Площадь прямоугольника: {area}")

#3
def str_tupl(text):
    return tuple(text)
result = str_tupl("Python")
print(result)

#4
def comp_num(a, b):
    if a > b:
        print(f"{a} больше {b}")
    elif a < b:
        print(f"{a} меньше {b}")
    else:
        print(f"{a} равно {b}")
comp_num(10, 5)
comp_num(3, 7)
comp_num(4, 4)

#5
def conv_str(value):
    if isinstance(value, (int, float)):
        return str(value)
    else:
        return value
print(conv_str(42))        # "42"
print(conv_str(3.14))      # "3.14"
print(conv_str("text"))     # "текст"

#6
def fill_ev_num(n):
    ev_num = []
    for i in range(2, n + 1, 2):
        ev_num.append(i)
    return ev_num
def fill_ev_numb2(n):
    return [i for i in range(2, n + 1, 2)]
print(fill_ev_num(10))

#7
def pr_us_ag(users_dict):
    for name, age in users_dict.items():
        print((name, age))
users = {"Stanislav": 18, "Odsrun": 17, "Alex": 19}
pr_us_ag(users)

#8
def day_of_week(day_number):
    days = {
        1: "Понедельник",
        2: "Вторник",
        3: "Среда",
        4: "Четверг",
        5: "Пятница",
        6: "Суббота",
        7: "Воскресенье"}
    return days.get(day_number)
print(day_of_week(1))
print(day_of_week(7))
print(day_of_week(6))
