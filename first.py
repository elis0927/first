import requests
r = requests.get("https://v1.hitokoto.cn/", timeout=10)
print(r.status_code)
print(r.json()["hitokoto"])