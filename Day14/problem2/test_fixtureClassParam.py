from functools import reduce

class TestParameterized:
    def test_sum_with_param(self, sumDataFix):
        data, expected = sumDataFix
        assert sum(data) == expected

    def test_product_with_param(self, prodDataFix):
        data, expected = prodDataFix
        assert reduce(lambda x, y: x * y, data) == expected
