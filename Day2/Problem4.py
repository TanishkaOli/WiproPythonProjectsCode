'''
    Name: Tanishka Oli
    ID:  31254
    Date: 10 July 2025
    Purpose: To check if a person is eligible for a driving license and display
      its validity based on their age.
'''
age = int(input("Enter your age: "))

if age < 18:
    print("Not eligible for a driving license.")
elif age < 35:
    print("Eligible for driving license: Validity 20 years")
elif age < 45:
    print("Eligible for driving license: Validity 10 years")
else:
    print("Eligible for driving license: Validity 5 years")