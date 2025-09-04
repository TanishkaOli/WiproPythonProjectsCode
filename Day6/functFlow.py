def funOne():
    print('statement inside funOne')
 
def funTwo():
    print('#1 statement inside funTwo')
    funOne()
    print('#2 statement inside funTwo')
 
def funThree():
    print('#1 statement inside funThree')
    funTwo()
    print('#2 statement inside funThree')
 
def funFour():
    print('#1 statement inside funFour')
    funThree()
    print('#2 statement inside funFour')
 
if __name__ == '__main__':
    funFour()
    print('-' * 50)
 