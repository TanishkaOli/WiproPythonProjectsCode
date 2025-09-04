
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
        default="beta",
        help="Environment to run tests against: unit, alpha, beta"
    )

import pytest

@pytest.fixture
def env(request):
    return request.config.getoption("--env")

@pytest.fixture
def exam(request):
    return request.config.getoption("--exam")

