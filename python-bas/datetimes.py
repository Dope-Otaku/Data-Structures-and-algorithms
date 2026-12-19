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

# print(day, month, year, hour, minute, second, timestamp)

try:
    feed = str(input("what is your name? "))
    dob = int(input("date of birth? "))
    age = year - dob
    print(f"you are {feed} and your age is {age}")
except TypeError:
    print(f"typeerror occured somewhere {TypeError}")
except NameError:
    print(f"nameerror occured at this point {NameError}")
except ValueError:
    print(f"valuerror occured at this point {ValueError}")
finally:
    print("block has been performed!")