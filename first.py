import requests
r = requests.get("https://v1.hitokoto.cn/", params={"c": "i"}, timeout=10)
print(r.status_code)
print(r.json()["hitokoto"])
if r.status_code == 200:
    print("请求成功")
    print(r.json())