'''
Name: Tanishka Oli  
ID: 31254  
Date: 18.07.2025  
Purpose: To check whether two input strings are anagrams using sorting after converting both to lowercase.
'''

str1 = input("Enter first string: ")
str2 = input("Enter second string: ")

# Convert both strings to lowercase for case-insensitive comparison
str1 = str1.lower()
str2 = str2.lower()

# Check if sorted characters of both strings are the same
if sorted(str1) == sorted(str2):
    print("The strings are anagrams.")
else:
    print("The strings are not anagrams.")
