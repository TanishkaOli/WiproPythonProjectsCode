'''
Name: Tanishka Oli
ID: 31254
Date: 18.07.2025
Purpose: To extract all words from the string that start with a capital letter.
'''

import re

text = "My name is Tanishka Oli and I live in New Delhi. I love Python and Regex."
pattern = r'\b[A-Z][a-z]*\b'

capital_words = re.findall(pattern, text)
print(capital_words)
