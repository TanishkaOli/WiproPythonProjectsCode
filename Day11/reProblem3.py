'''
Name: Tanishka Oli
ID: 31254
Date: 18.07.2025
Purpose: To normalize spacing by replacing multiple spaces with a single space.
'''

import re

text = "This    is   a   sentence     with    irregular spacing."
new_text = re.sub(r'\s+', ' ', text)

print(new_text)
