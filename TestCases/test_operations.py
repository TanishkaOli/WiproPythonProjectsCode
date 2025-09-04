# test_operations.py

from operations import count_vowels

def test_count_vowels():
    assert count_vowels("Hello World") == 3
    assert count_vowels("AEIOU") == 5
    assert count_vowels("Python") == 1
    assert count_vowels("bcdfg") == 0
    assert count_vowels("aEiOuXYZ") == 5
