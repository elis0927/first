import requests
import pytest

@pytest.fixture
def logged_in_session():
	s = requests.session()
	s.post("https://the-internet.herokuapp.com/authenticate",
		data={"usrename": "tomsmith", "password":
"SuperSecretPassword!"},
	timeout=15)
	return s