'''re.split(): Split Based on Pattern

Splits the string at each match of the pattern (like str.split(), but uses regex).

re.split(pattern, string)

'''

import re

text = "apple,banana;grapes|mango"
pattern = r'[;,|]'  # split on comma, semicolon, or pipe
print(f'Text: {text}')
# Split the string wherever we find , ; or |
result = re.split(pattern, text)
print(f'After spliting:',result)
