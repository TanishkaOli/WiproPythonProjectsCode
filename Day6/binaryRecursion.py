'''
Name   : Tanishka Oli  
ID     : 31254  
Date   : 14.07.25  
Purpose: To print the first 10 terms of the Fibonacci series using recursion.
'''

def fibo(num):
    if num <= 1:
        return 1
    return fibo(num - 1) + fibo(num - 2)

if __name__ == '__main__':
    for i in range(10):
        print(f'{i + 1}: {fibo(i)}')
    print('\n------------------------------------')
