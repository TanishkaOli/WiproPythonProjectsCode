'''
Name: Tanishka Oli
ID: 31254
Date: 18.07.2025
Purpose: To extract all dates in the DD-MM-YYYY format from a given string.
'''

import re

text = "Today is 18-07-2025 and tomorrow is 19-07-2025."
pattern = r'\d{2}-\d{2}-\d{4}'

dates = re.findall(pattern, text)
print(dates)
