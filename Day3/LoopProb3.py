''' Purpose:
To print first 30 Mersenne numbers using the formula 2^n - 1.
(Also check whether it’s a prime or not.)
'''


def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            return False
    return True

print("First 30 Mersenne Numbers:")
for n in range(1, 31):
    m = 2 ** n - 1
    status = "Prime" if is_prime(m) else "Not Prime"
    print(f"2^{n} - 1 = {m} --> {status}")