"""
Name: Tanishka Oli  
ID: 31254  
Date: 10.07.25  
Purpose: To calculate the day of the week (as a number from 0 to 6) for a given date 
         using Zeller's Congruence formula. This program returns the 'w' value which 
         corresponds to the day (0 = Sunday, 1 = Monday, ..., 6 = Saturday).
"""




dd, mm, yyyy = 16, 7, 2025
c, y = yyyy // 100, yyyy % 100

w = int(dd + (2.6 * mm - 0.2) + y + y //4 + c // 4 - 2 * c ) % 7
print(f'w value for {dd}/{mm}/{yyyy} is {w}')