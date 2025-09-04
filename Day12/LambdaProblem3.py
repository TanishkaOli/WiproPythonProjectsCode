items = ['apple', 'banana', 'orange', 'grape', ' umbrella']

# Check if string starts with a vowel
vowel_words = list(filter(lambda x: x.strip()[0].lower() in 'aeiou', items))

print(f'Strings starting with a vowel: {vowel_words}')
