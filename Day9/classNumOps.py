class NumOps:
    def __init__(self, num):
        self.num = num

    def isEven(self):
        return self.num % 2 == 0
    
    def isPrime(self):
        if self.num < 1:
            return False
        for i in range(2, int(self.num ** 0.5) + 1):
            if self.num % i == 0:
                return False
            
        return True
    
    def isArmstrong(self):
        n = self.num
        power= len (str(n))
        total = sum(int(digit) ** power for digit in str(n))
        return total == n
    
if __name__ == '__main__':
	obj = NumOps(10)
	print(f'10 --> {obj.isEven()}')
	print(f'10 --> {obj.isPrime()}')
	print(f'10 --> {obj.isArmstrong()}')
 
	obj1 = NumOps(153)
	print(f'153 --> {obj1.isEven()}')
	print(f'153 --> {obj1.isPrime()}')
	print(f'153 --> {obj1.isArmstrong()}')
 
	obj2 = NumOps(101)
	print(f'101 --> {obj2.isEven()}')
	print(f'101 --> {obj2.isPrime()}')
	print(f'101 --> {obj2.isArmstrong()}')