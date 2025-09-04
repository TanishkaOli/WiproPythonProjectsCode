'''
Function  callback'''

def funOne(func):
    print(f'Before Call Back')
    func()
    print(f'After Call Back')
    print('*' * 40)

def fun():
    print('fun() called')

def funTwo():
    print('funTwo() called')

if __name__== '__main__':
    funOne(fun)
    funOne(funTwo)