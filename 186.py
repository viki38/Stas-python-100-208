#1
import datetime
current_date1 = datetime.date.today()
current_weekday1 = current_date1.weekday()
print(f"дня недели (понедельник=0): {current_weekday1}")

#2
import datetime
current_date2 = datetime.date.today()
current_weekday2 = current_date2.weekday()
if current_weekday2 < 5:
    print("Сегодня рабочий день")
else:
    print("Сегодня выходной день")

#3
import datetime
target_date = datetime.date(2026, 11, 2)
weekday_zero = target_date.weekday()
weekday_one = target_date.isoweekday()
print(f"Дата: {target_date}")
print(f"День недели (понедельник=0): {weekday_zero}")
print(f"День недели (понедельник=1): {weekday_one}")
