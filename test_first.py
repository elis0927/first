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