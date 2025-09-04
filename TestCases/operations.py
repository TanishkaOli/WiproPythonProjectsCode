def toggle_bit(num: int, pos: int) -> int:
    return num ^ (1 << pos)


def toggle_nibble(num: int, pos: int) -> int:
    """
    Toggle the nibble (4 bits) at nibble-position derived from bit `pos`.
    """
    nibble_pos = pos // 4
    return num ^ (0xF << (nibble_pos * 4))



def is_even(num: int) -> bool:
    """
    Returns True if the number is even, otherwise False.
    Uses bitwise AND to determine parity.
    """
    return (num & 1) == 0


def ordinal_suffix(num: int) -> str:
    """
    Returns the number with its English ordinal suffix.
    Example: 1 -> '1st', 2 -> '2nd', 3 -> '3rd', 4 -> '4th', ...
    """
    if 11 <= num % 100 <= 13:
        suffix = 'th'
    else:
        suffix = {1: 'st', 2: 'nd', 3: 'rd'}.get(num % 10, 'th')
    return f"{num}{suffix}"


def get_list_ids(lst):
    """
    Returns the IDs of the original list and its aliases.
    """
    lstTwo = lst
    lstThree = lst
    return (id(lst), id(lstTwo), id(lstThree))


def generate_consecutive_numbers(start):
    """
    Generates a list of 100 consecutive numbers starting from 'start'.
    """
    return [start + i for i in range(100)]


def is_palindrome(word: str) -> bool:
    """
    Checks whether the given word is a palindrome.
    
    Args:
        word (str): The input word.
    
    Returns:
        bool: True if palindrome, False otherwise.
    """
    word = word.lower()
    return word == word[::-1]


def count_vowels(text):
    vowels = "aeiou"
    count = 0
    for char in text.lower():
        if char in vowels:
            count += 1
    return count


def funOne(a=1000, b=2000, *args, **kwargs):
    return (a, b, args, kwargs)


def isArmstrong(num):
    digits = str(num)
    power = len(digits)
    total = sum(int(d) ** power for d in digits)
    return total == num

def checkArmstrongNumber():
    num = int(input("Enter a number to check if it's an Armstrong number: "))
    if isArmstrong(num):
        print(f"{num} is an Armstrong number i.e. True")
    else:
        print(f"{num} is not an Armstrong number i.e. False")