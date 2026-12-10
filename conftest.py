import requests
import pytest


@pytest.fixture
def logged_in_session():
    s = requests.Session()
    resp = s.post("https://the-internet.herokuapp.com/authenticate",
                  data={"username": "tomsmith", "password": "SuperSecretPassword!"},
                  timeout=15)
    assert "You logged into a secure area!" in resp.text
    return s