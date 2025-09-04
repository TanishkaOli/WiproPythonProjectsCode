num = int(input('Enter a number: '))

cnt = 0
while cnt < 25:
    for i in range(2, num//2 + 1):
        if num % i == 0:
            break 
    else:
        print(num, end= ' ')
        cnt += 1
    num += 1