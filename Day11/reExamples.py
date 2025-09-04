import re

string = 'Welcome to Regular expression. Today is 18-07-2025 having 1, 2 or more digits'

print('*' * 40)
#Example 1: Match numbers with 2 or more digits
pattern = r'\d{2,}'  
print(re.findall(pattern, string))
print('*' * 40)

#Example 2: Match all digits (even single ones)
pattern = r'\d'
print(re.findall(pattern, string))
print('*' * 40)


#Example 3: Match words starting with capital letters
pattern = r'\b[A-Z]\w+'
print(re.findall(pattern, string))

print('*' * 40)
#\b – word boundary
#[A-Z] – uppercase starting letter
#\w+ – one or more word characters




#Example 4: Match words ending in "ion"
pattern = r'\w+ion\b'
print(re.findall(pattern, string))
print('*' * 40)

# Example 5: Match any non-digit characters (\D)
pattern = r'\D+'
print(re.findall(pattern, string))
print('*' * 40)

#Example 6: Match whitespace characters
pattern = r'\s'
print(re.findall(pattern, string))
print('*' * 40)

#Example 7: Match all words (\w+)
pattern = r'\w+'
print(re.findall(pattern, string))
print('*' * 40)

#Example 8: Match dates in format dd-mm-yyyy
pattern = r'\d{2}-\d{2}-\d{4}'
print(re.findall(pattern, string))
print('*' * 40)