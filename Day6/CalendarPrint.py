print('\nProblem1----------------------------------------\n')



def monthName(mm):
    months = ["", "January", "February", "March", "April", "May", "June",
              "July", "August", "September", "October", "November", "December"]
    if 1 <= mm <= 12:
        return months[mm]
    else:
        return "Invalid Month"

print("Month is :" ,monthName(12))
print("Month is :" ,monthName(0))


print('\nProblem2----------------------------------------\n')

def isLeap(year):
    return (year %4 ==0 and year % 400 !=0) or (year% 100 ==0)

print(isLeap(2020))
print(isLeap(1901))



print('\nProblem3----------------------------------------\n')


def maxDays(mm, yyyy):
    if mm == 2:
        return 29 if isLeap(yyyy) else 28
    elif mm in [1, 3, 5, 7, 8, 10, 12]:
        return 31
    elif mm in [4, 6, 9, 11]:
        return 30
    else:
        return -1
    
print("Maximum Days are :", maxDays(2, 2024))
print("Maximum Days are :", maxDays(6, 2025))
print("Maximum Days are :", maxDays(12, 2020))
print("Maximum Days are :", maxDays(13, 2020))




print('\nProblem4----------------------------------------\n')



def dayOfWeek(dd, mm, yyyy):
    if mm < 3:
        mm += 12
        yyyy -= 1
    k = yyyy % 100
    j = yyyy // 100
    h = (dd + (13*(mm + 1))//5 + k + (k//4) + (j//4) + 5*j) % 7
    return (h + 6) % 7

print("Days in a week are :", dayOfWeek(19, 7, 2025))





print('\nProblem5----------------------------------------\n')



def printCalendar(dd, mm, yyyy):
    print("Calendar for", monthName(mm), yyyy)
    print("Su Mo Tu We Th Fr Sa")

    start_day = dayOfWeek(1, mm, yyyy)     
    total_days = maxDays(mm, yyyy)        
   
    for i in range(start_day):
        print("   ", end="")

   
    for date in range(1, total_days + 1):
        print(f"{date:2}", end=" ")
        if (start_day + date) % 7 == 0:
            print()

    print()  

printCalendar(1,2,2000)
print ('\n____________________________________________\n')
printCalendar(1, 3, 2025)
print ('\n____________________________________________\n')
printCalendar(1, 2, 2025)