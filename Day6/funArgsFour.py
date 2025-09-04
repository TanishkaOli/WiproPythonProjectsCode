def funOne(a=1000, b=2000, *c):
    print(f'args a :{a} b:{b} c : {c}')
    print('*' * 40)

if __name__ == '__main__':
    funOne()
    funOne(10, 20, 30, 40, 50, 60, 70)
    funOne(10,20,30)
    funOne(10, 'Hello How',123.345)
    funOne((10, 'Hello How', 123.345), 20, 30)