import json, time, jwt, requests, re

# 环境变量的 7589 代理连不上 Google API，强制走 7890
S = requests.Session()
S.proxies = {"http": "http://127.0.0.1:7890", "https": "http://127.0.0.1:7890"}

with open(r'E:\新桌面\做网站\网站目录\gsc_service_account.json', encoding='utf-8') as f:
    key = json.load(f)

now = int(time.time())
claim = {
    "iss": key["client_email"],
    "scope": "https://www.googleapis.com/auth/webmasters",
    "aud": "https://oauth2.googleapis.com/token",
    "exp": now + 3600,
    "iat": now,
}
r = S.post("https://oauth2.googleapis.com/token",
    data={"grant_type": "urn:ietf:params:oauth:grant-type:jwt-bearer",
          "assertion": jwt.encode(claim, key["private_key"], algorithm="RS256")},
    timeout=30)
print(f"Token: HTTP {r.status_code}")
if r.status_code != 200:
    print(f"Token error: {r.text[:300]}")
    raise SystemExit(1)
token = r.json()["access_token"]
H = {"Authorization": f"Bearer {token}"}
site = "https://vortixkitchen.com/"
enc = requests.utils.quote(site, safe='')

# 1) 最近30天 点击/展示（按页面）
resp = S.post(
    f"https://www.googleapis.com/webmasters/v3/sites/{enc}/searchAnalytics/query",
    headers=H,
    json={"startDate": "2026-10-31", "endDate": "2026-11-30", "dimensions": ["page"], "rowLimit": 50},
    timeout=30,
)
print("\n=== GSC 最近30天表现（按页面）===")
if resp.status_code == 200:
    rows = resp.json().get("rows", [])
    total_clicks = sum(x.get("clicks", 0) for x in rows)
    total_impr = sum(x.get("impressions", 0) for x in rows)
    print(f"总点击: {total_clicks:.0f} | 总展示: {total_impr:.0f} | 有展示页面数: {len(rows)}")
    for x in rows:
        print(f"  {x['keys'][0]}  点击={x.get('clicks',0):.0f}  展示={x.get('impressions',0):.0f}")
else:
    print(f"Error {resp.status_code}: {resp.text[:300]}")

# 2) 关键词维度（哪些搜索词带来展示）
resp2 = S.post(
    f"https://www.googleapis.com/webmasters/v3/sites/{enc}/searchAnalytics/query",
    headers=H,
    json={"startDate": "2026-10-31", "endDate": "2026-11-30", "dimensions": ["query"], "rowLimit": 20},
    timeout=30,
)
print("\n=== 触发展示的搜索词 ===")
if resp2.status_code == 200:
    for x in resp2.json().get("rows", []):
        print(f"  \"{x['keys'][0]}\"  点击={x.get('clicks',0):.0f}  展示={x.get('impressions',0):.0f}")
else:
    print(f"Error {resp2.status_code}: {resp2.text[:200]}")

# 3) URL 检查：首页 + 博客 + 5篇文章
print("\n=== URL 收录状态检查 ===")
try:
    sm = requests.get("https://vortixkitchen.com/sitemap.xml", timeout=30).text
    urls = re.findall(r"<loc>(.*?)</loc>", sm)
    blog_urls = [u for u in urls if "/blog/" in u and u != "https://vortixkitchen.com/blog/"][:5]
except Exception as e:
    blog_urls = []
    print(f"  sitemap 读取失败: {str(e)[:80]}")
test_urls = ["https://vortixkitchen.com/", "https://vortixkitchen.com/blog/"] + blog_urls

for u in test_urls:
    r = S.post("https://searchconsole.googleapis.com/v1/urlInspection/index:inspect",
        headers=H, json={"inspectionUrl": u, "siteUrl": site}, timeout=30)
    if r.status_code == 200:
        res = r.json()["inspectionResult"]["indexStatusResult"]
        print(f"  [{res['verdict']}] ({res.get('indexingState','n/a')})  {u}")
    else:
        print(f"  ERROR {r.status_code}  {u}: {r.text[:150]}")

# 4) GSC 已登记的 sitemap 状态
print("\n=== GSC Sitemap 状态 ===")
r = S.get(f"https://www.googleapis.com/webmasters/v3/sites/{enc}/sitemaps", headers=H, timeout=30)
if r.status_code == 200:
    for s in r.json().get("sitemap", []):
        print(f"  {s.get('path')}  下载={s.get('lastDownloaded','?')}  待处理={s.get('isPending','?')}  已下载={s.get('isDownloaded','?')}")
else:
    print(f"Error {r.status_code}: {r.text[:200]}")
