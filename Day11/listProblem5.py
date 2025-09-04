"""
Program Name: Multiplication Table (1 to 5)
Purpose: This program creates a multiplication table from 1 to 5 using a list of lists.
Name: Tanishka Oli
ID: 31254
Date: 18-07-2025
"""

table = [[i * j for j in range(1, 6)] for i in range(1, 6)]
print("Multiplication Table (1 to 5):")
for row in table:
    print(row)
