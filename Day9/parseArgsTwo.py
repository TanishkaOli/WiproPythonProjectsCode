import argparse

# Setup argument parser
parser = argparse.ArgumentParser(description='Simple Calculator')
parser.add_argument('num1', type=float, help='First number')
parser.add_argument('operator', help='Operator (+, -, *, /, //, %, **)')
parser.add_argument('num2', type=float, help='Second number')
args = parser.parse_args()

num1, op, num2 = args.num1, args.operator, args.num2

# Perform operation
if op == '+':
    result = num1 + num2
elif op == '-':
    result = num1 - num2
elif op == '*':
    result = num1 * num2
elif op == '/':
    result = "Error: Division by zero" if num2 == 0 else num1 / num2
elif op == '//':
    result = "Error: Division by zero" if num2 == 0 else num1 // num2
elif op == '%':
    result = num1 % num2
elif op == '**':
    result = num1 ** num2
else:
    result = "Error: Unsupported operator"

# Print result
print(int(result) if isinstance(result, float) and result.is_integer() else result)
