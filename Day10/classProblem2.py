class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius

    @classmethod
    def fromCelsius(cls, temp_c):
        """Create Temperature object from Celsius"""
        return cls(temp_c)

    @classmethod
    def fromFahrenheit(cls, temp_f):
        """Create Temperature object from Fahrenheit"""
        celsius = (temp_f - 32) * 5 / 9
        return cls(celsius)

    @staticmethod
    def celsiusToFahrenheit(celsius):
        """Convert Celsius to Fahrenheit"""
        return (celsius * 9 / 5) + 32

    @staticmethod
    def fahrenheitToCelsius(fahrenheit):
        """Convert Fahrenheit to Celsius"""
        return (fahrenheit - 32) * 5 / 9

    def __str__(self):
        return f"Temperature: {self.celsius:.2f}°C | {self.celsiusToFahrenheit(self.celsius):.2f}°F"



if __name__ == '__main__':
    temp1 = Temperature.fromCelsius(25)

    temp2 = Temperature.fromFahrenheit(98.6)

  
    print("From Celsius:", temp1)
    print("From Fahrenheit:", temp2)

  
    print("\nStatic Method Conversions:")
    print("40°C to Fahrenheit:", Temperature.celsiusToFahrenheit(50))
    print("100°F to Celsius:", Temperature.fahrenheitToCelsius(100))
