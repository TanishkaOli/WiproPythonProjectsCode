# conftest.py

import pytest

# --- Register command line options ---
def pytest_addoption(parser):
    parser.addoption(
        "--env",
        action="store",
        default="dev",
        help="Environment to run tests against: dev, staging, prod"
    )
    parser.addoption(
        "--exam",
        action="store",
        default="unit",
        help="Exam phase: unit, alpha, beta, module, Integration"
    )
    parser.addoption(
        "--platform",
        action="store",
        default="Linux",
        help="Platform to run on: Linux, Windows, MacOS"
    )
    parser.addoption(
        "--prot",
        action="store",
        default="https",
        help="Protocol to use: https, sftp, ssh"
    )

# --- Fixtures to access the CLI options ---

@pytest.fixture
def env(request):
    return request.config.getoption("--env")

@pytest.fixture
def exam(request):
    return request.config.getoption("--exam")

@pytest.fixture
def platform(request):
    return request.config.getoption("--platform")

@pytest.fixture
def prot(request):
    return request.config.getoption("--prot")
