'''
Purpose: 

This Python program performs bit-level operations on a user-provided number. The operations include:
Checking the State of a Specific Bit (whether it's 0 or 1).
Toggling (Flipping) a Specific Bit using the Bitwise XOR operator.
Toggling an Entire Nibble (4 consecutive bits) starting from a given bit position.

'''









class BitOps:
    def __init__(self, num, pos):
        self.num = num  # the number to work on
        self.pos = pos  # position (0-indexed from right)

    def __str__(self):
        return f"Binary: {bin(self.num)}"

    def bitState(self):
        """Returns the state of the bit at position pos."""
        mask = 1 << self.pos
        return (self.num & mask) >> self.pos

    def bitToggle(self):
        """Toggles the bit at position pos."""
        mask = 1 << self.pos
        self.num ^= mask  # XOR toggles the bit

    def nibbleToggle(self):
        """Toggles 4 bits (nibble) starting at position pos."""
        mask = 0b1111 << self.pos  # Create a nibble mask at the given position
        self.num ^= mask  # XOR with mask to toggle nibble


# ---------- MAIN LOGIC ----------

# Accept input from user
num = int(input("Enter a number: "))
pos = int(input("Enter bit position to work on (0-indexed): "))

# Create object
bit = BitOps(num, pos)

print("\nOriginal:")
print(bit)

# Bit state
state = bit.bitState()
print(f"\nBit at position {pos} is:", "1 (Set)" if state else "0 (Unset)")

# Toggle bit
bit.bitToggle()
print("\nAfter toggling the bit:")
print(bit)

# Toggle nibble
bit.nibbleToggle()
print("\nAfter toggling the nibble (4 bits from position):")
print(bit)