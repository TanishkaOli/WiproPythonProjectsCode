from operations import funOne  # Replace 'your_module_name' with the file name (without .py)

def test_kwargs_only():
    result = funOne(num=10, name='Sudhakar P')
    assert result == (1000, 2000, (), {'num': 10, 'name': 'Sudhakar P'})

def test_args_and_kwargs():
    result = funOne(10, 20, 30, 40, 50, num=10, name='Sudhakar P')
    assert result == (10, 20, (30, 40, 50), {'num': 10, 'name': 'Sudhakar P'})

def test_only_args():
    result = funOne(10, 20, 30)
    assert result == (10, 20, (30,), {})

def test_many_args():
    result = funOne(10, 20, 30, 40, 50, 60, 70)
    assert result == (10, 20, (30, 40, 50, 60, 70), {})

def test_mixed_types():
    result = funOne(10, 'Hello How', 123.345)
    assert result == (10, 'Hello How', (123.345,), {})

def test_tuple_as_first_arg():
    result = funOne((10, 'Hello How', 123.345), 20, 30)
    assert result == ((10, 'Hello How', 123.345), 20, (30,), {})
