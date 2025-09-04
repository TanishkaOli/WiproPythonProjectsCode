'''
List Comprehension:

--> List comprehension is a shorter and more Pythonic way to create a new list 
    from an existing iterable (like a list, tuple, string, range, etc.).
    It allows us to filter, transform, and build lists in a single line of code.

    Syntax:

    [expression for item in iterable if condition]

    expression: Operation to apply on each item (e.g., x, x**2, x.upper())
    for item:	Loop to iterate over elements in the iterable
    if condition:	(Optional) Filter condition to include items in the result list
    
    #To be noted: important points

    1.List comprehension is faster than regular loops.
    2.Avoid overly complex expressions for readability.
    3.Nested list comprehensions are allowed.



Iterators:

    An iterator is an object that enables you to iterate over a sequence of 
    elements one at a time using a special protocol.

    Any object is called an iterator if it implements:

    1.__iter__() method - returns the iterator object itself

    2.__next__() method - returns the next value or raises StopIteration
    '''

#Example1: Square of numbers from 1 to 10

squares = [x**2 for x in range(1, 11)]
print(squares)  


#Example 2: Extract only vowels from a string

text = "Welcome to Python"
vowels = [ch for ch in text.lower() if ch in 'aeiou']
print(vowels)  


# Example 3: Convert strings to uppercase

words = ['hello', 'world']
upper_words = [w.upper() for w in words]
print(upper_words)  # Output: ['HELLO', 'WORLD']



#Built-in Iterators:

lst = [10, 20, 30]
it = iter(lst)
print(next(it))  # 10
print(next(it))  # 20
print(next(it))  # 30
# print(next(it)) → raises StopIteration

# Custom Iterator: Creating your own Class:

class CountDown:
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        val = self.current
        self.current -= 1
        return val

for num in CountDown(5):
    print(num, end=' ')  # Output: 5 4 3 2 1


#Use Case: Prime Number Iterator

def is_prime(n):
    return n > 1 and all(n % i != 0 for i in range(2, int(n**0.5)+1))

class PrimeIterator:
    def __init__(self, start, count):
        self.start = start
        self.count = count
        self.found = 0

    def __iter__(self):
        return self

    def __next__(self):
        while self.found < self.count:
            if is_prime(self.start):
                self.found += 1
                result = self.start
                self.start += 1
                return result
            self.start += 1
        raise StopIteration

for prime in PrimeIterator(100, 5):
    print(prime, end=' ')  # Output: 101 103 107 109 113




