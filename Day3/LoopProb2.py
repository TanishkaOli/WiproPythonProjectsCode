''' Purpose:
To print next 5 even and 5 odd numbers
 after a user-entered number.'''



num = int(input("Enter any number: "))

print("Even:", end=" ")
for i in range(num, num + 10):
    if i % 2 == 0:
        print(i, end=" ")
print()

print("Odd:", end=" ")
for i in range(num, num + 10):
    if i % 2 != 0:
        print(i, end=" ")
print()