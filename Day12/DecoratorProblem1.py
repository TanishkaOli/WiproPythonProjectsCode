import time
from functools import lru_cache

#  Decorator to time a function
def timeIt(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"\nExecution time of '{func.__name__}': {end - start:.6f} seconds")
        return result
    return wrapper

# Recursive factorial (no @timeIt here)
def factorial(num):
    if num == 0 or num == 1:
        return 1
    return num * factorial(num - 1)

# Memoized recursive Fibonacci (no @timeIt here)
@lru_cache(maxsize=None)
def fibo(num):
    if num <= 1:
        return num
    return fibo(num - 1) + fibo(num - 2)

# Apply timing to the top-level calls only
@timeIt
def runFactorial(n):
    print(f"Factorial of {n}: {factorial(n)}")

@timeIt
def runFibonacci(n):
    print(f"Fibonacci of {n}: {fibo(n)}")

# Main
if __name__ == "__main__":
    n = 10
    runFactorial(n)
    runFibonacci(n)
