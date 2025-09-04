'''
    Custom Iterator for Prime Numbers
'''

class PrimeGenerator:
    def __init__(self, start, count):
        self.start = start
        self.count = count
        self.generated = 0
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        while self.generated < self.count:
            if self._is_prime(self.current):
                prime = self.current
                self.current += 1
                self.generated += 1
                return prime
            self.current += 1
        raise StopIteration

    def _is_prime(self, num):
        if num < 2:
            return False
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                return False
        return True


if __name__ == '__main__':
    print("25 Prime numbers starting from 100:")
    for prime in PrimeGenerator(100, 25):
        print(prime, end=' ')
    print()
