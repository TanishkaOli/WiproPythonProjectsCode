from operations import isArmstrong, checkArmstrongNumber

def test_isArmstrong_true():
    assert isArmstrong(153) == True
    assert isArmstrong(9474) == True
    assert isArmstrong(370) == True

def test_isArmstrong_false():
    assert isArmstrong(123) == False
    assert isArmstrong(9475) == False

def test_checkArmstrongNumber_true(monkeypatch, capsys):
    monkeypatch.setattr('builtins.input', lambda: '153')
    checkArmstrongNumber()
    captured = capsys.readouterr()
    assert "153 is an Armstrong number i.e. True" in captured.out

def test_checkArmstrongNumber_false(monkeypatch, capsys):
    monkeypatch.setattr('builtins.input', lambda: '123')
    checkArmstrongNumber()
    captured = capsys.readouterr()
    assert "123 is not an Armstrong number i.e. False" in captured.out