'''
    Custom Iterator for Fibonacci Series
'''

class FibonacciSeries:
    def __init__(self, n):
        self.n = n
        self.count = 0
        self.a = 0
        self.b = 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.count >= self.n:
            raise StopIteration

        if self.count == 0:
            self.count += 1
            return 0
        elif self.count == 1:
            self.count += 1
            return 1
        else:
            self.count += 1
            self.a, self.b = self.b, self.a + self.b
            return self.b

if __name__ == '__main__':
    print("Fibonacci Series:")
    for num in FibonacciSeries(10):
        print(num, end=' ')
    print()
