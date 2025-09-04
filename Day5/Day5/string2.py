'''
Name: Tanishka Oli  
ID: 31254  
Date: 18.07.2025  
Purpose: To count the frequency of each character (including spaces and newlines) in a multi-line string using a dictionary.
'''

text = '''checking some strings here 
 this is to test here 
 the idea here is to keep count of each word'''

# Convert text to lowercase for uniformity
text = text.lower()

# Dictionary to store character frequencies
char_count = {}

# Count frequency of each character
for char in text:
    if char in char_count:
        char_count[char] += 1
    else:
        char_count[char] = 1

# Print each character and its frequency
for char in char_count:
    print(f"'{char}' : {char_count[char]}")
