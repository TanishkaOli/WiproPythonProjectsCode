import pytest
from functools import reduce

@pytest.fixture(params=[
    ([1, 2, 3], 6),
    ([2, 2, 2], 6),
    ([0, 6, 0], 6)
])
def sumDataFix(request):
    return request.param

@pytest.fixture(params=[
    ([1, 2, 3], 6),
    ([1, 3, 2], 6),
    ([2, 1, 3], 6)
])
def prodDataFix(request):
    return request.param

def test_sum_param(sumDataFix):
    data, expected = sumDataFix
    result = sum(data)
    print(f"[Param Sum] Data: {data}, Result: {result}")
    assert result == expected

def test_prod_param(prodDataFix):
    data, expected = prodDataFix
    result = reduce(lambda x, y: x * y, data)
    print(f"[Param Product] Data: {data}, Result: {result}")
    assert result == expected
