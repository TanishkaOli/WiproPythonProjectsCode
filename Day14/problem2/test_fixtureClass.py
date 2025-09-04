from pytest import fixture
from functools import reduce

@fixture(scope='class')
def sampleData():
    print("\n[Setup] sampleData Fixture")
    yield [1, 2, 3]
    print("[Teardown] sampleData Fixture")

class TestDataCheck:
    def test_sum(self, sampleData):
        result = sum(sampleData)
        print(f"[Class Test Sum] Data: {sampleData}, Result: {result}")
        assert result == 6

    def test_product(self, sampleData):
        result = reduce(lambda x, y: x * y, sampleData)
        print(f"[Class Test Product] Data: {sampleData}, Result: {result}")
        assert result == 6
