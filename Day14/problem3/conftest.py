import pytest

# Fixture that returns a username
@pytest.fixture
def username():
    return "admin"

# Fixture that returns a user profile dictionary
@pytest.fixture
def userProfile(username):
    return {"user": username, "role": "admin"}
