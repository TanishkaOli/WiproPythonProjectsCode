'''Purpose:
To find the day of the week for the 
1st day of a user-given month and year using'''


import datetime

month = int(input("Enter the month (1-12): "))
year = int(input("Enter the year: "))

first_day = datetime.date(year, month, 1)
day_index = first_day.weekday()  # Monday = 0, Sunday = 6

days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
print(f"1-{month}-{year} falls on a {days[day_index]}")