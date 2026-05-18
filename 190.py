import datetime
now = datetime.datetime.now()
formatted_date = now.strftime('%d.%m.%Y')
print(formatted_date)

#2
import datetime
now = datetime.datetime.now()
formatted_time = now.strftime('%H:%M:%S %Y/%m/%d:%A')
print(formatted_time)
