'''re.sub(): Substitute / Replace

Replaces all occurrences of the pattern with a replacement string.

re.sub(pattern, replacement, string)

'''


import re

text = "I love cats. Cats are cute."
pattern = r'cats'  # lowercase only
print(f'Original:',text)
# Replace 'cats' with 'dogs'
result = re.sub(pattern, 'dogs', text, flags=re.IGNORECASE)
print(f'After Replacing:',result)
