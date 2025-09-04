'''
Name: Tanishka Oli  
ID: 31254  
Date: 18.07.2025  
Purpose: To check whether a given word is a palindrome using string reversal.
'''

# Take input from user
text = input("Enter a word: ")

# Convert to lowercase to ensure case-insensitive comparison
text = text.lower()

# Check if the string is equal to its reverse
if text == text[::-1]:
    print("It is a palindrome")
else:
    print("It is not a palindrome")
