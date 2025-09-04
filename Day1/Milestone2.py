def findRepeat(s):
    """
    Finds the first repeating character in a string.
    Includes alphabets, digits, and special characters.

    Returns:
        The first repeated character (any type).
        Returns -1 if no character is repeated.
    """
    seen = set()

    for ch in s:
        if ch in seen:
            return ch
        seen.add(ch)

    return -1

# Function to test multiple cases
def test_findRepeat_cases():
    test_cases = {
        "12345673338910111213141516171820212223*": '3',   # From sample input
        "abcdef123456": -1,                               # No repetition
        "": -1,                                           # Empty string
        "...........": '.',                               # All special characters, repeating
    }

    for input_str, expected in test_cases.items():
        result = findRepeat(input_str)
        assert result == expected, f"Test failed for input '{input_str}': Expected {expected}, got {result}"
        print(f"'{input_str}' ➝ {result}")

# Run the tests
test_findRepeat_cases()
