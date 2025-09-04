'''
Name: Tanishka Oli
ID: 31254
Date: 18.07.2025
Purpose: To mask all digits in a string using the asterisk (*) symbol.
'''

import re

text = "User123 has 2 emails and 1 phone number."
masked = re.sub(r'\d', '*', text)

print(masked)
