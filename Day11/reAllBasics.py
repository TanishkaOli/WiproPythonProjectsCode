
#Email Validation
import re

pattern = r'^\w+@\w+\.\w{2,3}$'
result = re.match(pattern, 'test@example.com')  # ✅ Match
print(result)


#Mobile Number Validation

pattern = r'^[6-9]\d{9}$'
result = re.match(pattern, '9876543210')  # ✅ Valid
print(result)

#Find all words
text = "Python is fun"
result = re.findall(r'\w+', text)  # ['Python', 'is', 'fun']
print(result)


#Substitution(Replace)

result = re.sub(r'\s+', '-', 'Python    is  fun')  # 'Python-is-fun'
print(result)