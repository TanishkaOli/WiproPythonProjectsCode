# test_example.py

def setup_function():
    print("\nSetting up before test")

def teardown_function():
    print("Cleaning up after test")

def test_sample():
    assert 1 + 1 == 2
