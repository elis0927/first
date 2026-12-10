import requests

def test_hitokoto():
	r = requests.get("https://v1.hitokoto.cn/", params={"c": "i"},
timeout=10)
	assert r.status_code == 200
	assert r.json()["type"] == "i"

def test_bad_category():
	r = requests.get("https://v1.hitokoto.cn/", params={"c": "zzz"},
timeout=10)
	assert r.status_code ==400
	body = r.json()
	assert body["status"] == 400
	assert body["message"] != ""
	assert body["data"] == []

def test_post_echo():
	r = requests.post("https://httpbin.org/post", json={"user": "elis", "pwd": "123"}, 
timeout=10)
	assert r.status_code ==200
	body = r.json()
	assert body["json"]["user"] == "elis"
	assert body["form"] == {}

def test_session_cookie():
	s = requests.session()
	s.get("https://httpbin.org/cookies/set?token=abc123", 
timeout=10)
	r = s.get("https://httpbin.org/cookies", 
timeout=10)
	assert r.json()["cookies"]["token"] == "abc123"

def test_login_flow():
	s = requests.session()
	r = s.post("https://the-internet.herokuapp.com/authenticate",
		data={"username": "tomsmith", "password":
"SuperSecretPassword!"},
		timeout=15)
	assert r.status_code == 200
	assert r.url.endswith("/secure")
	assert "You logged into a secure area!" in r.text
	page = s.get("https://the-internet.herokuapp.com/secure",
timeout=15)
	assert page.status_code == 200
	assert "tomsmith" in page.text

def test_login_bad_username():
	s = requests.session()
	r = s.post("https://the-internet.herokuapp.com/authenticate",
		data={"username": "wrong", "password":
"SuperSecretPassword!"},
		timeout=15)
	assert "Your username is invalid!" in r.text

def test_login_bad_password():
	s = requests.session()
	r = s.post("https://the-internet.herokuapp.com/authenticate",
		data={"username": "tomsmith", "password": "wrong"},
		timeout=15)
	assert "Your password is invalid!" in r.text






















