from operations import toggle_bit  # Replace with actual module name

def test_toggle_bit():
    # Toggling 3rd bit (counting from 0) in 10 (1010)
    assert toggle_bit(10, 3) == 2     # 1010 ^ 1000 => 0010

    # Toggling 0th bit in 5 (0101)
    assert toggle_bit(5, 0) == 4      # 0101 ^ 0001 => 0100

    # Toggling 1st bit in 7 (0111)
    assert toggle_bit(7, 1) == 5      # 0111 ^ 0010 => 0101

    # Toggling 2nd bit in 0 (0000)
    assert toggle_bit(0, 2) == 4      # 0000 ^ 0100 => 0100

    # Toggling 4th bit in 31 (11111)
    assert toggle_bit(31, 4) == 15    # 11111 ^ 10000 => 01111
