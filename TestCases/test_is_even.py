# test_is_even.py

from operations import is_even

def test_is_even():
    assert is_even(4) == True        # Even
    assert is_even(7) == False       # Odd
    assert is_even(0) == True        # Edge case: zero is even
    assert is_even(-2) == True       # Negative even
    assert is_even(-3) == False      # Negative odd
