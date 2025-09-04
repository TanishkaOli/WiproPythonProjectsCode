import argparse

# Setup parser
parser = argparse.ArgumentParser(description="Simple Calculator")

# Positional arguments
parser.add_argument("num1", type=float, help="First number")
parser.add_argument("operator", choices=["+", "-", "*", "/", "//", "%", "**"], help="Math operator")
parser.add_argument("num2", type=float, help="Second number")

args = parser.parse_args()

# Shortcut variables
n1, op, n2 = args.num1, args.operator, args.num2

# Simple calculation using match-case (Python 3.10+), or if-else if older
if op == "+":
    result = n1 + n2
elif op == "-":
    result = n1 - n2
elif op == "*":
    result = n1 * n2
elif op == "/":
    result = "Cannot divide by zero" if n2 == 0 else n1 / n2
elif op == "//":
    result = "Cannot divide by zero" if n2 == 0 else n1 // n2
elif op == "%":
    result = "Cannot divide by zero" if n2 == 0 else n1 % n2
elif op == "**":
    result = n1 ** n2

# Print result
print(result)
