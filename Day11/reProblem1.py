'''Name: Tanishka Oli
ID: 31254
Date: 18.07.2025
**Purpose**: To check whether a given string is a valid email address using regex.

'''



import re

pattern = r'^\w+@\w+\.\w{2,3}$'  # Matches pattern like test@example.com
email = 'test@example.com'

if re.match(pattern, email):
    print("Valid Email")
else:
    print("Invalid Email")
