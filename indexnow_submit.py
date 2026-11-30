import json, requests

KEY = "50f220d962d0f9f8b86fdeb0af825360"
HOST = "vortixkitchen.com"
KEY_URL = f"https://{HOST}/{KEY}.txt"

# 读取 sitemap 的所有 URL
with open(r'E:\新桌面\做网站\网站目录\sitemap.xml', encoding='utf-8') as f:
    import re
    urls = re.findall(r"<loc>(.*?)</loc>", f.read())

payload = {"host": HOST, "key": KEY, "urlList": urls}
print(f"提交 {len(urls)} 个 URL 到 IndexNow (Bing/Yandex)...")

endpoints = [
    "https://api.indexnow.org/indexnow",
    "https://www.bing.com/indexnow",
]
for ep in endpoints:
    try:
        r = requests.post(ep, json=payload, timeout=30)
        print(f"  {ep} -> HTTP {r.status_code}  {r.text[:100]}")
    except Exception as e:
        print(f"  {ep} -> ERROR: {str(e)[:120]}")

# 验证 key 文件在线
try:
    r = requests.get(KEY_URL, timeout=20)
    print(f"Key 文件在线检查: HTTP {r.status_code}  content={r.text.strip()[:60]}")
except Exception as e:
    print(f"Key 文件检查失败: {str(e)[:120]}")
