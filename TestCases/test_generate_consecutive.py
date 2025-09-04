from operations import generate_consecutive_numbers

def test_generate_consecutive_numbers():
    result = generate_consecutive_numbers(100)
    assert result[:5] == [100, 101, 102, 103, 104]
    assert result[-1] == 199
    assert len(result) == 100

    result2 = generate_consecutive_numbers(0)
    assert result2[:5] == [0, 1, 2, 3, 4]