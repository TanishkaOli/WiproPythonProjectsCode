# Problem 4: Create a matrix
# Purpose: To take rows and columns as input and build a matrix with sequential numbers



rows, cols = 3, 4
matrix = []
count = 1
for i in range(rows):
    row = []
    for j in range(cols):
        row.append(count)
        count += 1
    matrix.append(row)

for r in matrix:
    print(*r)
print(matrix)

print("\n" + "="*50 + "\n")