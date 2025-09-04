import sys
sys.path.append('/home/anshu/Desktop/workspace/WIPRO/Day6')  # add Day6 first

from binaryRecursion import fibo        # Now this will work
from funOp import is_palindrome 
from funOp import is_prime   
from funOp import is_armstrong     # Also from Day6

if __name__ == '__main__':
    print("\nFirst 25 prime numbers starting from a given number (e.g., 10):\n")
    start = 10
    count = 0
    num = start

while count < 25:
    if is_prime(num):
        print(num, end=' ')
        count += 1
    num += 1

print()

print("\nPalindrome numbers between 1 and 5000:\n")
for num in range(1, 5000):
        if is_palindrome(num):
            print(num, end=' ')
print() 

print("\nArmstrong numbers between 1 and 100000:\n")
for i in range(1, 100001):
    if is_armstrong(i):
        print(i, end=' ')
print() 

