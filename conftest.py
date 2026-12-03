import pytest
from api.api_client import APIClient


@pytest.fixture
def api_client():
    client = APIClient("https://jsonplaceholder.typicode.com")
    yield client
    client.session.close()
