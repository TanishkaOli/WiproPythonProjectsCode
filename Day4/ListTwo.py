lst = [10,20,'one', 'two', 123.345, 12500.58]
print('lst: ', lst)
print('lst: ', *lst)
print(f'lst: {lst}')

lst.append(1000)
print('lst: ', *lst)

lst.insert(0, 2000)
print('lst: ', *lst)

lstTwo = [10, 20, 30, 40, 50]
print('1.  lstTwo: ',lstTwo)
lst.extend(lstTwo)
print('2.  lstTwo: ',lstTwo)
print('lst: ', *lst)