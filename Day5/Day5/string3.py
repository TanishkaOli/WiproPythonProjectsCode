'''
Name: Tanishka Oli  
ID: 31254  
Date: 18.07.2025  
Purpose: To convert a number written in words (like "fifty five crore...") into its numeric form using a dictionary and logic for Indian number system.
'''

def words_to_number(text):
    nums = {
        'one': 1, 'two': 2, 'three': 3, 'four': 4, 'five': 5,
        'six': 6, 'seven': 7, 'eight': 8, 'nine': 9, 'ten': 10,
        'eleven': 11, 'twelve': 12, 'thirteen': 13, 'fourteen': 14, 'fifteen': 15,
        'sixteen': 16, 'seventeen': 17, 'eighteen': 18, 'nineteen': 19,
        'twenty': 20, 'thirty': 30, 'forty': 40, 'fifty': 50, 'sixty': 60,
        'seventy': 70, 'eighty': 80, 'ninety': 90,
        'hundred': 100, 'thousand': 1000, 'lakhs': 100000, 'lakh': 100000,
        'crore': 10000000
    }

    words = text.lower().split()
    total = 0
    current = 0

    for word in words:
        if word in nums:
            val = nums[word]
            if val >= 100:
                if current == 0:
                    current = 1
                current *= val
            else:
                current += val
        elif word == 'and':
            continue
        else:
            continue
        if word in ['thousand', 'lakh', 'lakhs', 'crore']:
            total += current
            current = 0

    total += current
    return total

# Input string
input_text = "fifty five crore thirty four lakhs twenty three thousand two hundred and sixty seven"

result = words_to_number(input_text)
print(result)
