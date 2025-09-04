from arithmeticFun import mult, divf

def test_MultFirst():
    assert mult(10, 20) == 200

def test_MultSecond():
    assert mult(10, -20) == -200

def test_DivfFirst():
    assert divf(100, -20) == -5.0

def test_DivfSecond():
    assert divf(100, 20) == 5.0

def test_DivfThird():
    import pytest
    with pytest.raises(ZeroDivisionError):
        assert divf(100, 0)