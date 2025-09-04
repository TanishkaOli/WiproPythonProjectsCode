from operations import is_palindrome

def test_is_palindrome():
    assert is_palindrome("Madam") is True
    assert is_palindrome("Racecar") is True
    assert is_palindrome("Python") is False
    assert is_palindrome("Noon") is True
    assert is_palindrome("") is True       # Empty string is a palindrome
    assert is_palindrome("12321") is True
    assert is_palindrome("123456") is False
