'''
'''


def funOne(num):
    if num <= 10:
        print(num,end='')
        funOne(num +1)
        print(num,end='')

if __name__== '__main__':
    funOne(1)
    print('\n-----------------------------------')
