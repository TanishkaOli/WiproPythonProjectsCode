start, end = 1, 10
evenNumbers = (x for x in range(start, end + 1) if x % 2 == 0)

for i in evenNumbers:
    print(i, end=' ')
print()
