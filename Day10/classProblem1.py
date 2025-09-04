class Student:
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.grade = float(grade)

    @classmethod

    def from_string(cls, data_str):
        name, age, grade = data_str.split('|')
        return cls(name, age, grade)
    
    @staticmethod

    def is_pass(grade):
        return grade >= 50
    
    def __str__(self):
         return f"Name: {self.name} | Age: {self.age} | Grade: {self.grade}"
    
if __name__ == '__main__':
    student1 = Student("Riya", 20, 72)
    student2 = Student.from_string("Kunal|22|45")

    print("Student 1:", student1)
    print("Student 2:", student2)

    print("\nPass Status:")
    print(f"{student1.name} has {'Passed' if Student.is_pass(student1.grade) else 'Failed'}")
    print(f"{student2.name} has {'Passed' if Student.is_pass(student2.grade) else 'Failed'}")