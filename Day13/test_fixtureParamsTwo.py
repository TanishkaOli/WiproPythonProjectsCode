"""
Name    : Tanishka Oli  
ID      : 31254  
Date    : 21.07.25  
Purpose : Use class-scoped pytest fixture with parameterized test data
          to validate the sum of elements in a list using tuple unpacking.
"""

from pytest import fixture
from functools import reduce

# ----------- Parameterized Fixture -----------
@fixture(params=[([1, 2, 3], 6), ([3, 2, 1], 6), ([2, 3, 5], 10)])
def sampleData(request):
    print('\nsetup class scoped...')
    yield request.param
    print('teardown class scoped...')
    print('*' * 40)

# ----------- Class-based Test Case -----------
class TestClassOne:
    def test_One(self, sampleData):
        col, res = sampleData
        print(f'\ntestOne()...with col: {col} and res: {res}')
        assert sum(col) == res
