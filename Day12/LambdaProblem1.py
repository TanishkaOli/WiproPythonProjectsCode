strings = ['hello', '', 'world', '', 'python']

# Use filter with lambda to remove empty strings
non_empty = list(filter(lambda x: x != '', strings))

print(f'Non-empty strings: {non_empty}')
