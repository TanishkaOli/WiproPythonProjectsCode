# assignment1/test_unit_wordCount.py

from wordCount import countLines, countWords, countCharacters

def test_countLines():
    text = "Line1\nLine2\nLine3"
    assert countLines(text) == 3

def test_countWords():
    text = "Hello world! Welcome to testing."
    assert countWords(text) == 5

def test_countCharacters():
    text = "abc 123"
    assert countCharacters(text) == 7
