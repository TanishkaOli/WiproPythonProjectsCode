class Employee:
    raise_percent = 1.05

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def apply_raise(self):
        self.salary *= self.raise_percent

    @classmethod
    def setRaisePercent(cls, amount):
        cls.raise_percent = amount  # modifies the class variable

    @staticmethod
    def isWorkday(day):
        return day.lower() not in ('saturday', 'sunday')
    

if __name__ == '__main__':
    emp1 = Employee('Alice', 50000)
    print("Before Raise:")
    print(f"Name: {emp1.name}")
    print(f"Salary: ₹{emp1.salary:.2f}")

    emp1.apply_raise()
    print("\nAfter First Raise:")
    print(f"Name: {emp1.name}")
    print(f"Salary: ₹{emp1.salary:.2f}")

    Employee.setRaisePercent(1.10) 

    emp1.apply_raise()

    print("\nAfter Second Raise (Updated Raise Percent):")
    print(f"Name: {emp1.name}")
    print(f"Salary: ₹{emp1.salary:.2f}")

    print("\nIs Sunday a workday?", Employee.isWorkday("Sunday"))