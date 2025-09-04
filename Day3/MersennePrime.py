'''Purpose:
To print the first 8 Mersenne primes, which are of the form:
2ⁿ − 1 and the result is also a prime number.

'''

print("\nFirst 8 Mersenne Prime Numbers:")
count = 0
n = 2

while count < 8:
    m = 2 ** n - 1
    if m < 2:
        n += 1
        continue
    is_prime = True
    for i in range(2, int(m ** 0.5) + 1):
        if m % i == 0:
            is_prime = False
            break
    if is_prime:
        print(f"2^{n} - 1 = {m}")
        count += 1
    n += 1