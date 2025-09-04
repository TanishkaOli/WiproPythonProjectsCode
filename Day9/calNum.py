import sys

if len(sys.argv) != 4:
    print("Error: Insufficient arguments")
    
else:
    try:
        num1 = float(sys.argv[1])
        operator = sys.argv[2]
        num2 = float(sys.argv[3])

        if operator == '+':
            print(int(num1 + num2) if num1.is_integer() and num2.is_integer() else num1 + num2)
        elif operator == '-':
            print(int(num1 - num2) if num1.is_integer() and num2.is_integer() else num1 - num2)
        elif operator == '*':
            print(int(num1 * num2) if num1.is_integer() and num2.is_integer() else num1 * num2)
        elif operator == '/':
            if num2 == 0:
                print("Error: Division by zero")
            else:
                print(num1 / num2)
        elif operator == '//':
            if num2 == 0:
                print("Error: Division by zero")
            else:
                print(int(num1) // int(num2))
        elif operator == '%':
            print(num1 % num2)
        elif operator == '**':
            print(num1 ** num2)
        else:
            print("Error: Unsupported operator")
    except ValueError:
        print("Error: Invalid number input")
