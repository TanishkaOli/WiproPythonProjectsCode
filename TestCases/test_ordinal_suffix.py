from operations import ordinal_suffix

def test_ordinal_suffix():
    assert ordinal_suffix(1) == "1st"
    assert ordinal_suffix(2) == "2nd"
    assert ordinal_suffix(3) == "3rd"
    assert ordinal_suffix(4) == "4th"
    assert ordinal_suffix(11) == "11th"