def fibo(num):
    if num <= 1:
        return 1
    return fibo(num -1 ) + fibo(num - 2)

if __name__ == '__main__':
    for i in range (10):
        print(f' {i +1}: {fibo(i)}')
    print('\n------------------------------------')