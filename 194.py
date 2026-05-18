import time
now = time.time()
utc_time = time.gmtime(now)
utc_hours = utc_time.tm_hour
utc_minutes = utc_time.tm_min

print(f"UTC время: {utc_hours:02d}:{utc_minutes:02d}")
print(f"Полный объект UTC: {utc_time}")
