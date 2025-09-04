"""
Name    : Tanishka Oli  
ID      : 31254  
Date    : 21.07.25  
Purpose : Demonstrate the use of a basic pytest fixture to share data (`sample`)
          between multiple test functions and assert specific conditions.
"""

import pytest
 
# ----------- Fixture -----------
@pytest.fixture
def sample():
    print('Setup Part of my Fixture')
    return 100
 
# ----------- Test Functions -----------
def test_funOne(sample):
    print('test_funOne() called')
    assert sample == 100
 
def test_funTwo(sample):
    print('test_funTwo() called')
    assert sample - 2 == 98
