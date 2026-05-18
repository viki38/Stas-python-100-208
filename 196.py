#1
import time
dt_str = '24/07/2015 16:1'
now = time.time()
dt_struct = time.strptime(dt_str, '%d/%m/%Y %H:%M')
dt_epoch = time.mktime(dt_struct)
res = now - dt_epoch
print(res)

#2
import time
dt1_str = '12/02/23 10:12:54'
dt2_str = '31/12/24 19:38:21'
dt1_struct = time.strptime(dt1_str, '%d/%m/%y %H:%M:%S')
dt2_struct = time.strptime(dt2_str, '%d/%m/%y %H:%M:%S')
dt1_epoch = time.mktime(dt1_struct)
dt2_epoch = time.mktime(dt2_struct)
res = dt2_epoch - dt1_epoch
print(res)

#3
import time
dt1_str = '12/02/23 10:12:54'
dt2_str = '31/12/24 19:38:21'
dt1_struct = time.strptime(dt1_str, '%d/%m/%y %H:%M:%S')
dt2_struct = time.strptime(dt2_str, '%d/%m/%y %H:%M:%S')
dt1_epoch = time.mktime(dt1_struct)
dt2_epoch = time.mktime(dt2_struct)
seconds_diff = dt2_epoch - dt1_epoch
days_diff = seconds_diff / 86400
print(days_diff)
