'''
lstOne = [[10, 20], [30, 40]]
print('1.  lstOne: ',lstOne)
lstTwo = lstOne.copy()
print(f'2.  lstOne: {lstOne} with id {id(lstOne)}')
print(f'2.  lstTwo: {lstTwo} with id {id(lstTwo)}')
lstOne[0][0] = 1000
print(f'3.  lstOne: {lstOne} with id {id(lstOne)}')
print(f'3.  lstTwo: {lstTwo} with id {id(lstTwo)}')
'''
lstOne = [[10, 20], [30, 40]]
print('1.  lstOne: ',lstOne)
lstTwo = lstOne.copy()
print(f'2.  lstOne: {lstOne} with id {id(lstOne)}')
print(f'2.  lstTwo: {lstTwo} with id {id(lstTwo)}')
lstOne[0] = 10
print(f'3.  lstOne: {lstOne} with id {id(lstOne)}')
print(f'3.  lstTwo: {lstTwo} with id {id(lstTwo)}')