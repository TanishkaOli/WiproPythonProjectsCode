def test_envValue(env):
    print(f"\nEnvironment value passed: {env}")
    assert env in ['dev', 'staging', 'prod'], "Invalid environment!"


def test_examValue(exam):
    print(f"\nExam value passed: {exam}")
    assert exam in ['unit','alpha','beta']