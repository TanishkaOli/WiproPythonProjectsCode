class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):  # This is an instance method
        return 3.14 * self.radius * self.radius

    def __str__(self):
        return f'Circle with radius: {self.radius}'

if __name__ == '__main__':
    c1 = Circle(5)
    print(c1)                # Circle with radius: 5
    print("Area:", c1.area())  # Area: 78.5
