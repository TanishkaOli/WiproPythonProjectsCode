def is_leap(year):
    """
    Determine whether the given year is a leap year.
    
    A year is a leap year if:
    - It is divisible by 4, and
      - Not divisible by 100, unless also divisible by 400.
    
    Returns:
        True if it is a leap year, False otherwise.
    """
    if (year % 4 == 0):
        if (year % 100 == 0):
            if (year % 400 == 0):
                return True
            else:
                return False
        else:
            return True
    else:
        return False


# Function to test multiple cases
def test_is_leap_cases():
    test_cases = {
        1990: False,  # Not divisible by 4
        2100: False,  # Divisible by 100 but not by 400
        2000: True,   # Divisible by 400
        2200: False,  # Divisible by 100 but not 400
        2400: True,   # Divisible by 400
        1800: False,  # Divisible by 100 but not 400
        1992: True,   # Divisible by 4, not by 100
        2023: False,  # Not divisible by 4
        2024: True    # Divisible by 4, not 100
    }

    for year, expected in test_cases.items():
        result = is_leap(year)
        assert result == expected, f"test failed for year {year}: Expected {expected}, got {result}"
        print(f"{year} ➝ {result}")

# Run test cases
test_is_leap_cases()