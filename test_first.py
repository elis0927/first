import requests

def test_hitokoto():
	r = requests.get("https://v1.hitokoto.cn/", params={"c": "i"},
timeout=10)
	assert r.status_code == 200
	assert r.json()["type"] == "i"