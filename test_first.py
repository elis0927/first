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
