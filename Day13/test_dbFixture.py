"""
Name    : Tanishka Oli  
ID      : 31254  
Date    : 21.07.25  
Purpose : Use a fixture to simulate a mock database connection and verify that it is established correctly.
"""

import pytest

# Fixture that mocks a database connection
@pytest.fixture
def dbConnection():
    return "MockDBConnection"

# Test function using the dbConnection fixture
def test_db_connection_not_none(dbConnection):
    assert dbConnection is not None
    assert dbConnection == "MockDBConnection"
