''' Purpose:
To accept a number from the user and print a formatted 10×10 table, where:

First row contains numbers from num to num + 9

Remaining rows show multiplication of the row number with each number in the first row'''


num = int(input("Enter a number: "))
print()

# First row: numbers from num to num+9
for i in range(10):
    print(f"{num + i:<5}", end="")
print()

# Remaining rows: (num + row) * (num + column)
for i in range(10):
    row_num = num + i
    for j in range(10):
        col_num = num + j
        print(f"{row_num * col_num:<5}", end="")
    print()