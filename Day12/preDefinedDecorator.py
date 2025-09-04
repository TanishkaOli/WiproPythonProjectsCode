from functools import lru_cache

@lru_cache(maxsize=None)  # Unlimited cache
def fibo(num):
    if num <= 1:
        return num
    return fibo(num - 1) + fibo(num - 2)

def FiboCaller():
    from sys import argv
    if len(argv[1:]) == 0:
        print("Usage: python script.py <number>")
        num = 10
    else:
        num = int(argv[1])


    for i in range(num):
        print(f"fibo({i+1}) --> {fibo(i)}")

if __name__ == "__main__":
    FiboCaller()
