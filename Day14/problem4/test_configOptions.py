# test_configOptions.py

def test_cli_options(env, exam, platform, prot):
    print(f"\nEnvironment : {env}")
    print(f"Exam        : {exam}")
    print(f"Platform    : {platform}")
    print(f"Protocol    : {prot}")

    assert env in ["dev", "staging", "prod"]
    assert exam in ["unit", "alpha", "beta", "module", "Integration"]
    assert platform in ["Linux", "Windows", "MacOS"]
    assert prot in ["https", "sftp", "ssh"]
