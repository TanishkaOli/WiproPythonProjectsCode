from pytest import fixture
from functools import reduce

@fixture
def sumData():
    return ([1, 2, 3], 6)

@fixture
def prodData():
    return ([1, 2, 3], 6)

def test_sum_data(sumData):
    data, expected = sumData
    result = sum(data)
    print(f"[Sum] Data: {data}, Result: {result}")
    assert result == expected

def test_prod_data(prodData):
    data, expected = prodData
    result = reduce(lambda x, y: x * y, data)
    print(f"[Product] Data: {data}, Result: {result}")
    assert result == expected
