num = int(input("Enter a number: "))

if 11 <= num % 100 <= 13:
    suffix = 'th'
else:
    suffix = {1: 'st', 2: 'nd', 3: 'rd'}.get(num % 10, 'th')

print(f"{num}{suffix}")