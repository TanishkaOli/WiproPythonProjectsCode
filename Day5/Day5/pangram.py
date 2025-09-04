'''
Name: Tanishka Oli  
ID: 31254  
Date: 18.07.2025  
Purpose: To check whether a given sentence is a **pangram** (i.e., contains every letter of the English alphabet at least once).
'''

# Take input from user
text = input("Enter a sentence: ")

# Convert the sentence to lowercase for case-insensitive comparison
text = text.lower()

# Define all letters of the English alphabet
alphabet = "abcdefghijklmnopqrstuvwxyz"
is_pangram = True

# Check if each letter in the alphabet is present in the text
for letter in alphabet:
    if letter not in text:
        is_pangram = False
        break

# Output the result
if is_pangram:
    print("It is a pangram.")
else:
    print("It is not a pangram.")
