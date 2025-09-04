# test_simple_class.py

class TestSimple:
    @classmethod
    def setup_class(cls):
        print("\nSetting up test data...")
        cls.data = [
            (1, 2, 3),
            (5, 5, 10),
            (-1, 1, 0),
            (3, 4, 7)  # This will fail (3+4 != 8 is False)
        ]

    @classmethod
    def teardown_class(cls):
        print("\nCleaning up test data...")
        cls.data = []

    def test_add1(self):
        x, y, result = self.data[0]
        print(f"Testing: {x} + {y} == {result}")
        assert x + y == result

    def test_add2(self):
        x, y, result = self.data[1]
        print(f"Testing: {x} + {y} == {result}")
        assert x + y == result

    def test_add3(self):
        x, y, result = self.data[2]
        print(f"Testing: {x} + {y} == {result}")
        assert x + y == result

    def test_add4(self):
        x, y, result = self.data[3]
        print(f"Testing: {x} + {y} == {result}")
        assert x + y == result  # This will fail (3+4 = 7 != 8)
