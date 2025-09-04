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

for idx in range(100):
    for cnt in range(2, nums[idx]//2 + 1):
        if nums[idx] % cnt == 0:
            nums[idx] = 0
            break

print(nums)

