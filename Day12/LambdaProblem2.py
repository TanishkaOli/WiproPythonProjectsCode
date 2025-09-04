words = ['cat', 'elephant', 'tiger', 'giraffe']

# Use max with lambda to find the longest string
longest = max(words, key=lambda x: len(x))

print(f'Longest string: {longest}')
