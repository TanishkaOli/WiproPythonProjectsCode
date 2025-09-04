'''
Name: Tanishka Oli  
ID: 31254  
Date: 18.07.2025  
Purpose: To count the frequency of each word in a given multi-line string using a dictionary.
'''

text = '''Checking some strings here 
 this is to test here 
 the idea here is to keep count of each word'''

# Convert entire text to lowercase to ensure case-insensitive counting
text = text.lower()

# Split text into words
words = text.split()

# Dictionary to store word counts
word_count = {}

# Count frequency of each word
for word in words:
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1

# Display word frequencies
for word in word_count:
    print(word, ":", word_count[word])
