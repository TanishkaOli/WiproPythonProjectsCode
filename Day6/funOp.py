def is_even(num):
    return num % 2 == 0

print(is_even(10))
print(is_even(5))

print('--------------------------------------')
def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True


print(is_prime(11))
print(is_prime(15))

print('--------------------------------------')

def is_palindrome(num):
    return str(num) ==  str(num)[::-1]
print(is_palindrome("121"))
print(is_palindrome("234"))


print('---------------------------------------')

def is_armstrong(num):
    digits = str(num)
    power = len(digits)
    total = sum(int(d)**power for d in digits)
    return num == total

print(is_armstrong(153))
print(is_armstrong(123))

print('---------------------------------------')


def isFactorial(num):
    if num < 1:
        return False
    
    i = 1
    fact = 1
    
    while fact < num:
        i = i + 1
        fact = fact * i
    
    return fact == num

print(isFactorial(6))     
print(isFactorial(24))    
print(isFactorial(100)) 

print('---------------------------------------')


def isLeap(Year):
    if (Year % 4 == 0 and Year % 100 != 0) or (Year % 400 == 0):
        return True
    else:
        return False
print(isLeap(2020))
print(isLeap(1900))
