lstOne = [10, 20, 30, 40, 50]
print('1.  lstOne: ',lstOne)
print('*' * 50)
lstTwo = lstOne
print(f'2.  lstOne: {lstOne} with id {id(lstOne)}')
print(f'2.  lstTwo: {lstTwo} with id {id(lstTwo)}')
print('*' * 50)
lstThree = lstOne
print(f'3.  lstOne: {lstOne} with id {id(lstOne)}')
print(f'3.  lstTwo: {lstTwo} with id {id(lstTwo)}')
print(f'3.  lstThree: {lstThree} with id {id(lstThree)}')