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

# try:
#     feed = str(input("what is your name? "))
#     dob = int(input("date of birth? "))
#     age = year - dob
#     print(f"you are {feed} and your age is {age}")
# except TypeError:
#     print(f"typeerror occured somewhere {TypeError}")
# except NameError:
#     print(f"nameerror occured at this point {NameError}")
# except ValueError:
#     print(f"valuerror occured at this point {ValueError}")
# finally:
#     print("block has been performed!")



#enumerate when we are interested in the index of a list we use enumerate

countries = ['Finland', 'Sweden', 'Norway', 'Denmark', 'Iceland']
fruits = ['banana', 'orange', 'mango', 'lemon', 'lime']  

for index, i in enumerate(countries):
    if i == "Finland":
        print(f"the country {i} is placed at index {index}")

countries_fruits= []
for f, v in zip(countries, fruits):
    countries_fruits.append({'country':f, 'fruits':v})

print(countries_fruits)

