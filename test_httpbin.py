import pytest
import requests

BASE = "https://httpbin.org/"

@pytest.mark.parametrize("code", [200, 201, 204, 400, 401, 403,
                                  404, 500, 503])
def test_status_code(code):
	r = requests.get(f"{BASE}/status/{code}", timeout=10)
	assert r.status_code == code

def test_bearer_ok():
    r = requests.get(f"{BASE}/bearer",
                     headers={'Authorization': "Bearer abc123"},
                     timeout=10)
    assert r.status_code == 200
    assert r.json()["authenticated"] is True
    assert r.json()["token"] == "abc123"

def test_bearer_missing_token():
    r = requests.get(f"{BASE}/bearer", timeout=10)
    assert r.status_code == 401

def test_basic_auth():
    r = requests.get(f"{BASE}/basic-auth/elis/123456",
                     auth=("elis", "123456"), timeout=10)
    assert r.status_code == 200
    assert r.json()["authenticated"] is True

def test_basic_auth_wrong():
    r = requests.get(f"{BASE}/basic-auth/elis/123456",
                     auth=("elis", "wrong"), timeout=10)
    assert r.status_code == 401

def test_delay_timeout():
    with pytest.raises(requests.exceptions.ReadTimeout):
        requests.get(f"{BASE}/delay/3", timeout=1)

def test_redirection_history():
    r = requests.get(f"{BASE}/redirect/2", timeout=10)
    assert r.status_code == 200
    assert len(r.history) == 2

def test_headers_echo():
    r = requests.get(f"{BASE}/headers", headers={"X-Test":
"hello"},timeout=10)
    assert r.json()["headers"]["X-Test"] == "hello"

def test_query_params_echo():
    r = requests.get(f"{BASE}/get", params={"a":"1", "b": "2"},
                     timeout=10)
    assert r.json()["args"] == {"a": "1", "b": "2"}

def test_json_echo():
    r = requests.post(f"{BASE}/post", json={"name": "elis", "age": 20}, timeout=10)
    assert r.json()["json"] == {"name": "elis", "age": "20"} or r.json()["json"]["name"] == "elis"


def test_form_echo():
    r = requests.post(f"{BASE}/post", data={"name": "elis"}, timeout=10)
    assert r.json()["form"] == {"name": "elis"}


def test_cookie_session():
    s = requests.Session()
    s.get(f"{BASE}/cookies/set", params={"token": "abc123"}, timeout=10)
    r = s.get(f"{BASE}/cookies", timeout=10)
    assert r.json()["cookies"]["token"] == "abc123"

def test_gzip_decoded():
    r = requests.get(f"{BASE}/gzip", timeout=10)
    assert r.status_code == 200
    assert r.json()["gzipped"] is True

