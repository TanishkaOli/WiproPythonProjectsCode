"""
Program Name: Filter Positive Numbers from List
Purpose: This program filters out all negative numbers from a given list and prints only the non-negative values.
Name: Tanishka Oli
ID: 31254
Date: 18-07-2025
"""

nums = [-3, 5, -1, 7, 0]
positive_nums = [n for n in nums if n >= 0]
print("Filtered numbers:", positive_nums)
