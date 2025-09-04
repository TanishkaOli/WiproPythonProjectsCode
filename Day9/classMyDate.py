import calendar
from datetime import date

class MyDate:
    def __init__(self, dd, mm, yyyy):  # Constructor
        self.dd = dd
        self.mm = mm
        self.yyyy = yyyy

    def isLeap(self):
        return calendar.isleap(self.yyyy)

    def maxDays(self):
        return calendar.monthrange(self.yyyy, self.mm)[1]

    def monthName(self):
        return calendar.month_name[self.mm]

    def printCal(self, newMonth=0, newYear=0):
        m = newMonth if newMonth != 0 else self.mm
        y = newYear if newYear != 0 else self.yyyy
        print(calendar.month(y, m))

    def printJulianCal(self, newMonth=0, newYear=0):
        m = newMonth if newMonth != 0 else self.mm
        y = newYear if newYear != 0 else self.yyyy
        print(calendar.TextCalendar(calendar.SUNDAY).formatmonth(y, m))



    def julianDay(self):
        return date(self.yyyy, self.mm, self.dd).timetuple().tm_yday


# Example Usage
if __name__ == '__main__':
    obj = MyDate(16, 7, 2025)
    print(f"Leap Year? {obj.isLeap()}")
    print(f"Max Days: {obj.maxDays()}")
    print(f"Month Name: {obj.monthName()}")
    print(f"Julian Day: {obj.julianDay()}")
    print("Standard Calendar:")
    obj.printCal()
    print("Julian Calendar:")
    obj.printJulianCal()
