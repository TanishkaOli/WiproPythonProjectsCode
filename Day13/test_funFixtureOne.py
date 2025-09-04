# test_sample_data_func.py
from pytest import fixture
from functools import reduce

@fixture
def sampleData():
    print("\n[Setup] Creating sample data ...")
    yield [1, 2, 3]
    print("[Teardown] Destroying sample data ...")

def test_sum(sampleData):
    print("\n[test_sum] Function-based test")
    assert sum(sampleData) == 6

def test_product(sampleData):
    print("\n[test_product] Function-based test")
    assert reduce(lambda x, y: x * y, sampleData) == 6
