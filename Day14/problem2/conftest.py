from pytest import fixture
from functools import reduce


# -------- Shared Fixtures --------

@fixture
def sumData():
    return ([1, 2, 3], 6)

@fixture
def prodData():
    return ([1, 2, 3], 6)

    # -------- Parameterized Fixtures --------

import pytest

@fixture(params=[
    ([1, 2, 3], 6),
    ([2, 2, 2], 6),
    ([3, 1, 2], 6)
])
def sumDataFix(request):
    return request.param

@fixture(params=[
    ([1, 2, 3], 6),
    ([1, 3, 2], 6),
    ([2, 1, 3], 6)
])
def prodDataFix(request):
    return request.param