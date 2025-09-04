import sys

# Check if required arguments are passed
if len(sys.argv) != 3:
    print("Usage: python voting.py <name> <age>")
    sys.exit(1)

name = sys.argv[1]
age = int(sys.argv[2])

if age >= 18:
    print(f"Hello {name}, you are eligible to vote.")
else:
    print(f"Hello {name}, you are not eligible to vote.")