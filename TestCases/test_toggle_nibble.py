# test_toggle_nibble.py

from operations import toggle_nibble

def test_toggle_nibble():
    assert toggle_nibble(10, 5) == 250        # 10 (00001010), toggle 1st nibble => 00100101 = 37
    assert toggle_nibble(0, 0) == 15         # 00000000 ^ 00001111 = 00001111
    assert toggle_nibble(255, 0) == 240      # 11111111 ^ 00001111 = 11110000
    assert toggle_nibble(4095, 8) == 255       # 0xFFF ^ (0xF << 8) => 0xFFF ^ 0xF00 = 0
    assert toggle_nibble(43690, 12) == 23210    # 0b1010101010101010 ^ nibble at 3rd nibble => 0000000011011010
