
# from pytest import fixture

# @fixture
# def username():
#     return "admin"

# @fixture
# def userProfile(username):
#     return {"user": username, "role": "admin"}

# def test_user_name(userProfile):
#     print("[Test] Checking username in dictionary")
#     assert userProfile["user"] == "admin"

# def test_user_role(userProfile):
#     print("[Test] Checking role in dictionary")
#     assert userProfile["role"] == "admin"



# test_user_profile_class.py
from pytest import fixture

@fixture(scope="class")
def username():
    return "admin"

@fixture(scope="class")
def userProfile(username):
    return {"user": username, "role": "admin"}

class TestUserProfile:
    def test_username(self, userProfile):
        print("[Test] Class: Checking username")
        assert userProfile["user"] == "admin"

    def test_role(self, userProfile):
        print("[Test] Class: Checking role")
        assert userProfile["role"] == "admin"

