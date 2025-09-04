'''Purpose:
To find and print the first 25 prime numbers starting from a user-given number.'''


start = int(input("Enter a number: "))
count = 0
num = start

print("\nFirst 25 prime numbers starting from", start)
while count < 25:
    if num < 2:
        num += 1
        continue
    is_prime = True
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            is_prime = False
            break
    if is_prime:
        print(num, end="  ")
        count += 1
    num += 1
print()