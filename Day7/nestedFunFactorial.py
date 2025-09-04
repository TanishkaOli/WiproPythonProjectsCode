def calculateFactorial():
    def is_factorial(num):
        if num == 0 or num == 1:
            return 1
        else:
            return num * is_factorial(num - 1)

    num = int(input("Enter a number to find its factorial: "))
    result = is_factorial(num)
    print(f"Factorial of {num} is: {result}")


calculateFactorial()
