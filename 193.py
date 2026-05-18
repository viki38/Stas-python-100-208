#1
import time
now = time.time()
res = time.localtime(now)

print(res)

#2
print(res.tm_hour)

#3
import time

dt = 1602314100.0
res = time.localtime(dt)
print(res)