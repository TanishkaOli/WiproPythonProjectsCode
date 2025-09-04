class MathOps:
    @staticmethod
    def is_even(num):
        return num % 2 == 0

    @staticmethod
    def square(n):
        return n * n

if __name__ == '__main__':
    print("Is 10 even?", MathOps.is_even(10))     # True
    print("Square of 7:", MathOps.square(7))      # 49
