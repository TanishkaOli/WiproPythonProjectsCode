'''
    accept first number from user and store 100 
    consecutive values into a list.
    Enter a num: 100
    100 101 102 103 104 105 ... 199
'''
#start = int(input('Enter a number: '))
start = 1000
nums = []
for i in range(100):
    nums.append(start + i)

for idx in range(100):
    for cnt in range(2, nums[idx]//2 + 1):
        if nums[idx] % cnt == 0:
            nums[idx] = 0
            break
print(*nums)

zeroCnt, maxZeroes, first, last = 0,0,0,0
for i in range(100):
    if nums[i] == 0 :
        zeroCnt += 1
    else:
        if zeroCnt > maxZeroes:
            maxZeroes = zeroCnt
            last, first = nums[i], nums[i] - zeroCnt - 1 
        zeroCnt = 0

print(f'{maxZeroes} zeroes between {first} and {last}')