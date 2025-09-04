from pytest import fixture

# ---------- Fixtures ----------

@fixture
def username():
    print("\n[Fixture] Providing username")
    return "admin"

@fixture
def userProfile(username):
    print("[Fixture] Creating user profile")
    return {"user": username, "role": "admin"}

# ---------- Function-Based Tests ----------

def test_check_username(userProfile):
    print(f"[Test] Checking username: {userProfile['user']}")
    assert userProfile['user'] == "admin"

def test_check_role(userProfile):
    print(f"[Test] Checking role: {userProfile['role']}")
    assert userProfile['role'] == "admin"
