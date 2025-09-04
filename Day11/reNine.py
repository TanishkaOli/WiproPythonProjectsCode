'''re.compile(): Compile a Pattern
Converts a regular expression into a regex object, which can be reused.

regex_object = re.compile(pattern)

'''

import re

pattern = re.compile(r'\d{2}-\d{2}-\d{4}')  # dd-mm-yyyy format
text = "Today is 18-07-2025 and tomorrow is 19-07-2025"
print(f'Text:', text)
# Find all dates using compiled pattern
matches = pattern.findall(text)
print(matches)
