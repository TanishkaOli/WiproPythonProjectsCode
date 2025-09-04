# Problem 2: Display months with corresponding number of days
# Purpose: To associate each month with its typical number of days



month_days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
months = ['January', 'February', 'March', 'April', 'May', 'June',
          'July', 'August', 'September', 'October', 'November', 'December']
for i in range(12):
    print(f"{months[i]}: {month_days[i]} days")

print("\n" + "="*50 + "\n")
