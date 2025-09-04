def sumNumbers(num):
    sum = 0
    for var in range(num + 1):
        sum += var
    return sum  # ✅ outside the loop

if __name__ == '__main__':
    res = sumNumbers(10)
    print(f'Sum: {res}')
