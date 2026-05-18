#1
from datetime import datetime

current_time1 = datetime.now()
formatted_time1 = current_time1.strftime("%H:%M:%S")
print(formatted_time1)

#2
from datetime import datetime

current_datetime2 = datetime.now()
formatted_datetime2 = current_datetime2.strftime("%Y-%m-%d %H:%M:%S")
print(formatted_datetime2)