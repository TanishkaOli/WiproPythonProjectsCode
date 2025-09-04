# test_user_profile_class.py

from pytest import fixture

# ---------- Fixtures ----------

@fixture(scope='class')
def username():
    print("\n[Fixture] Setting up username")
    return "admin"

@fixture(scope='class')
def userProfile(username):
    print("[Fixture] Creating user profile")
    return {"user": username, "role": "admin"}

# ---------- Class-Based Tests ----------

class TestUserProfile:

    def test_check_username(self, userProfile):
        print(f"\n[Test] Username is: {userProfile['user']}")
        assert userProfile['user'] == "admin"

    def test_check_role(self, userProfile):
        print(f"\n[Test] Role is: {userProfile['role']}")
        assert userProfile['role'] == "admin"
