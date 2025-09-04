def funOne(num):
    print(f'funOne({num}) called')

def funTwo(num):
    print(f'funTwo({num}) called')

if __name__ == '__main__':
    funOne = OuterFun(funOne)  # InnerFun is returned and stored
    funOne(100)


    funTwo = OuterFun(funTwo)
    funTwo('Some strings here')