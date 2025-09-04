def calculate_average(n, elements):
    # Validate n
    if not isinstance(n, int) or n <= 0:
        return "Error: The length of the list must be a non-negative integer."
    
    if len(elements) != n:
        return "Error: Number of elements does not match n."

    # Validate elements
    for el in elements:
        if not isinstance(el, int):
            return "Error: You must enter a numeric value."

    avg = sum(elements) / n
    return f"{avg:.2f}"

def main():
    try:
        n_input = input("Enter the length of the list: ")
        if not n_input.isdigit():
            print("Error: You must enter a numeric value.")
            return
        n = int(n_input)
        if n <= 0:
            print("Error: The length of the list must be a non-negative integer.")
            return
        
        elements = []
        for i in range(n):
            el = input(f"Enter element {i+1}: ")
            if el.lstrip('-').isdigit():
                elements.append(int(el))
            else:
                print("Error: You must enter a numeric value.")
                return
        
        result = calculate_average(n, elements)
        print(result)
    except Exception as e:
        print(f"Unexpected Error: {e}")

# ---------------------- TESTS ----------------------

import pytest

def test_valid_average():
    assert calculate_average(3, [10, 20, 30]) == "20.00"

def test_n_not_positive():
    assert calculate_average(0, []) == "Error: The length of the list must be a non-negative integer."
    assert calculate_average(-5, []) == "Error: The length of the list must be a non-negative integer."

def test_n_not_integer():
    assert calculate_average("abc", []) == "Error: The length of the list must be a non-negative integer."  # Because type check fails

def test_elements_not_numeric():
    assert calculate_average(3, [10, "x", 30]) == "Error: You must enter a numeric value."

def test_elements_length_mismatch():
    assert calculate_average(3, [10, 20]) == "Error: Number of elements does not match n."

def test_negative_numbers():
    assert calculate_average(3, [-10, -20, -30]) == "-20.00"

if __name__ == "__main__":
    main()
