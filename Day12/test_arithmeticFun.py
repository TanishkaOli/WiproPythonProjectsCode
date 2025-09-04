from arithmeticFun import add, sub

def test_addFirst():
    assert add(10,20) == 30

def test_addSecond():
    assert add(100,200) == 300

def test_subFirst():
    assert sub(20,10) == 10

def test_subSecond():
    assert sub(200,100) == 100