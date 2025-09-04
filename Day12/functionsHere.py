nums = [i for i in range (1, 11)]
newNums = list (map (lambda x: x*2, nums) )
print(f'Nums: {nums} • \nnewNums: {newNums}')
5
8
10
filteredNums = list(filter(lambda x: x % 2 == 0, nums) )
print(f' Fileterd Nums: {filteredNums}')
from functools import reduce
product = reduce (lambda x,y: x * y, nums)
print(f'product: {product}')