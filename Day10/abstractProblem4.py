from abc import ABC, abstractmethod

# Base Class: Person
class Person:
    def __init__(self, name, email):
        self.name = name
        self.email = email

# Abstract Class: Employee (inherits Person)
class Employee(Person, ABC):
    def __init__(self, name, email, salary):
        super().__init__(name, email)
        self.salary = salary

    @abstractmethod
    def calculateBonus(self):
        pass

# Subclass: Manager
class Manager(Employee):
    def calculateBonus(self):
        return self.salary * 0.20  # 20% bonus

# Subclass: Developer
class Developer(Employee):
    def calculateBonus(self):
        return self.salary * 0.10  # 10% bonus

# Subclass: Intern
class Intern(Employee):
    def calculateBonus(self):
        return 0  # No bonus

# Driver Code
if __name__ == '__main__':
    staff = [
        Manager("Anand", "anand@xyz.com", 90000),
        Developer("Bobby", "bobby@xyz.com", 60000),
        Intern("Chanti", "chanti@xyz.com", 5000)
    ]

    for emp in staff:
        print(f"{emp.name} bonus: ₹{emp.calculateBonus():.2f}")
