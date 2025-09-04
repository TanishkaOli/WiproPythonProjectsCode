class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age


    def __str__(self):
        return f'Name: {self.name}\t\t Age: {self.age}'
    

class Student(Person):
    def __init__(self, name, age, grade):
        super().__init__(name, age)
        self.grade = grade

    def __str__(self):
        return f'{super().__str__()} \tGrade: {self.grade}'
    
    
if __name__ == '__main__':
     student1 = Student("Tanishka", 20, 92)

     print(student1)