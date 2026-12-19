from datetime import datetime as dt
# print(dir(datetime))

now = dt.now()

day = now.day
month = now.month
year = now.year
hour = now.hour
minute = now.minute
second = now.second
timestamp = now.timestamp()

print(day, month, year, hour, minute, second, timestamp)