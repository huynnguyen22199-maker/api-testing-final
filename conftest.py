import pytest
import requests
from dotenv import load_dotenv
import os
load_dotenv()
BASE_URL = "https://jsonplaceholder.typicode.com"
@pytest.fixture
def api_client():
    return requests.Session()

@pytest.fixture
def base_url():
    return BASE_URL