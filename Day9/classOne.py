class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def Print(self):
        print(f"Name: {self.name}\t\t Age: {self.age}")

if __name__== '__main__':
    person1 = Person('Ritika Pandey', 25)
    person2 = Person('Tanishka OLi', 22)

    person1.Print()
    person2.Print()