def fibGenerator(n):
    a, b = 0, 1
    count = 0
    while count < n:
        print(f'Yielding: {a}')  # Debug print
        yield a
        a, b = b, a + b
        count += 1

if __name__ == '__main__':
    n = 10
    fib = fibGenerator(n)
    
    for i in fib:
        print(i, end=' ')
    print()
