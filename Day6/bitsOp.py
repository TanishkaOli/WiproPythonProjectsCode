'''
Name   : Tanishka Oli
ID     : 31254
Date   : 14.07.25
Purpose: Bitwise operations - State check, Toggle, Rotations, Nibble toggle
'''

print('BitState---------------------------------------')

def bitState(num, pos):
    bit = (num >> pos) & 1
    if bit == 1:
        print("ON")
    else:
        print("OFF")

bitState(10, 1)     # Bit at position 1 of 1010 (binary) is ON
bitState(101, 3)    # Bit at position 3 of 1100101 (binary) is ON


print('BitToggle---------------------------------------')

def bitToggle(num, pos):
    return num ^ (1 << pos)  # Flip the bit at the given position

print(bitToggle(10, 1))  # Toggle bit 1 of 10 (1010)
print(bitToggle(10, 3))  # Toggle bit 3 of 10 (1010)


print('LeftRotate---------------------------------------')

def leftRotate(num, nbits):
    INT_BITS = 32
    nbits %= INT_BITS
    return ((num << nbits) | (num >> (INT_BITS - nbits))) & 0xFFFFFFFF

print(leftRotate(10, 2))  # Left rotate 10 (1010) by 2 bits


print('RightRotate---------------------------------------')

def rightRotate(num, nbits):
    INT_BITS = 32
    nbits %= INT_BITS
    return ((num >> nbits) | (num << (INT_BITS - nbits))) & 0xFFFFFFFF

print(rightRotate(10, 2))  # Right rotate 10 (1010) by 2 bits


print('NibbleToggle---------------------------------------')

def nibbleToggle(num, pos):
    mask = 0xF << (pos * 4)  # Create a nibble mask for the position
    toggled = num ^ mask     # Toggle the nibble using XOR
    print(f"Original: {bin(num)}")
    print(f"Toggled : {bin(toggled)}")
    return toggled

print(nibbleToggle(0b10101010, 1))  # Toggle the 2nd nibble (position 1)
