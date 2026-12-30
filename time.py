# import datetime 
import datetime as dt

"""
Class	        Purpose

date	        Work with dates (year, month, day)
time	        Work with time (hours, minutes, seconds)
datetime	    Work with both date and time
timedelta	    Calculate differences between dates and times
"""

# Default format for dates is YYYY-MM-DD
# today = dt.date.today()

# print(today)

# print(today.day)
# print(today.month)
# print(today.year)

# print(today.weekday())

"""
Weekday numbering:
Number	Day
0	    Monday
1	    Tuesday
2	    Wednesday
3	    Thursday
4	    Friday
5	    Saturday
6	    Sunday
"""


# module.class.function() --> object

# current = datetime.datetime.now()
# current = dt.datetime.now()
# print(current)

# print(current.hour)
# print(current.minute)
# print(current.second)
# print(current.microsecond)



# Creating Custom Date and Time

# birthday = datetime.date(year=2005, month=10, day=29)
# birthday = dt.date(year=2005, month=10, day=29)
# print(birthday)
# print(birthday.year)
# print(birthday.month)
# print(birthday.day)
# print(birthday.weekday())

# birthtime = datetime.time(hour=10, minute=48, second=23)
# birthtime = dt.time(hour=10, minute=48, second=23)
# print(birthtime)
# print(birthtime.hour)
# print(birthtime.minute)
# print(birthtime.second)

# Create your own birthdate using datetime constructor/class
# dt.datetime()
# dt.datetime(year, month, day, hour, minute, second)

