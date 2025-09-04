"""
Name    : Tanishka Oli  
ID      : 31254  
Date    : 21.07.25  
Purpose : Demonstrate the use of class-scoped Pytest fixtures to test sum and product operations on sample data
"""

from pytest import fixture
from functools import reduce

@fixture(scope='class')
def sampleData():
    print("\n[Setup] Creating sample data ...")
    yield [1, 2, 3]
    print("[Teardown] Destroying sample data ...")

class TestSampleData:
    def test_sum(self, sampleData):
        print("\n[test_sum] ...")
        assert sum(sampleData) == 6

    def test_product(self, sampleData):
        print("\n[test_product] ...")
        assert reduce(lambda x, y: x * y, sampleData) == 6
