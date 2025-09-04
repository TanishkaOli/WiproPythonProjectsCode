'''
    Dunder methods
        __init__() --> constructor for initializing object
        __str__() --> when you print object or use str(object)
'''
 
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
   
    def __str__(self):
        return f'Name: {self.name}\t\t Age: {self.age}'
 
if __name__ == '__main__':
    person1 = Person('Anand Sharma', 45) #creating an object  
    person2 = Person('Anandamayi', 38) #creating an object  
       
    print(person1)
    print(person2)
 
    print(str(person1))
    print(str(person2))
   
 
 
class Person:    
    def __init__(self):#self to say my current object
        print(f'__init__() called {self.__init__}')
 
    def Print(self):
        print(f'Print() called {self.Print}')
 
if __name__ == '__main__':
    person1 = Person()
    person2 = Person()    
 
    person1.Print()
    person2.Print()
 