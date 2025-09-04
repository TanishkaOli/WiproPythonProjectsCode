'''
    accept first number from user and store 100 
    consecutive values into a list.
    Enter a num: 100
    100 101 102 103 104 105 ... 199

'''
start = int(input('Enter a number: '))
nums = []
for i in range(100):
    nums.append(start + i)
print(nums)

