"""
Problem #2: Extract all vowels from a given string.
Name: Tanishka Oli
ID: 31254
Date: 18-07-2025
"""

input_string = "Welcome to Python Programming!"
vowels = [ch for ch in input_string if ch.lower() in 'aeiou']
print("Vowels in the string:")
print(vowels)
