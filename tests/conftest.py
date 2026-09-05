"""Shared fixtures for the QA portfolio test suite."""
import pytest
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
TIMEOUT = 10


@pytest.fixture(scope="session")
def api():
    """Session object with base URL and timeout pre-configured."""
    session = requests.Session()
    session.headers.update({"Content-Type": "application/json"})
    session.base_url = BASE_URL
    session.timeout = TIMEOUT
    return session


@pytest.fixture(scope="session")
def base_url():
    return BASE_URL
