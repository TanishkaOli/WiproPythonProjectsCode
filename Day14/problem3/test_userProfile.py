# test_userProfile.py

def test_user_profile(userProfile):
    print(f"\nUser profile: {userProfile}")
    assert userProfile["user"] == "admin"
    assert userProfile["role"] == "admin"
