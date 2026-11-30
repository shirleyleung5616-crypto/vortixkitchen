import json, time, jwt, requests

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
token = requests.post("https://oauth2.googleapis.com/token",
    data={"grant_type": "urn:ietf:params:oauth:grant-type:jwt-bearer", "assertion": jwt.encode(claim, key["private_key"], algorithm="RS256")},
    timeout=30).json()["access_token"]
H = {"Authorization": f"Bearer {token}"}
site = "https://vortixkitchen.com/"

# 1) Search analytics: last 30 days clicks/impressions
resp = requests.post(
    f"https://www.googleapis.com/webmasters/v3/sites/{requests.utils.quote(site, safe='')}/searchAnalytics/query",
    headers=H,
    json={"startDate": "2026-10-31", "endDate": "2026-11-30", "dimensions": ["page"], "rowLimit": 25},
    timeout=30,
)
print("=== GSC Performance (last 30 days, by page) ===")
if resp.status_code == 200:
    rows = resp.json().get("rows", [])
    if not rows:
        print("No click/impression data rows.")
    total_clicks = sum(r.get("clicks", 0) for r in rows)
    total_impr = sum(r.get("impressions", 0) for r in rows)
    print(f"Total clicks: {total_clicks:.0f} | Total impressions: {total_impr:.0f}")
    for r in rows:
        print(f"  {r['keys'][0]}  clicks={r.get('clicks',0):.0f}  impr={r.get('impressions',0):.0f}")
else:
    print(f"Error {resp.status_code}: {resp.text[:300]}")

# 2) Inspect key URLs indexing status
print("\n=== URL Inspection (indexing status) ===")
test_urls = [
    "https://vortixkitchen.com/",
    "https://vortixkitchen.com/blog/",
]
# sample blog articles
sm = requests.get("https://vortixkitchen.com/sitemap.xml", timeout=30).text
import re
urls = re.findall(r"<loc>(.*?)</loc>", sm)
blog_urls = [u for u in urls if "/blog/" in u and u != "https://vortixkitchen.com/blog/"][:5]
test_urls += blog_urls

for u in test_urls:
    r = requests.post(
        "https://searchconsole.googleapis.com/v1/urlInspection/index:inspect",
        headers=H,
        json={"inspectionUrl": u, "siteUrl": site},
        timeout=30,
    )
    if r.status_code == 200:
        res = r.json()["inspectionResult"]
        status = res["indexStatusResult"]["verdict"]
        detail = res["indexStatusResult"].get("indexingState", "n/a")
        print(f"  [{status}] ({detail})  {u}")
    else:
        print(f"  ERROR {r.status_code} for {u}: {r.text[:200]}")

# 3) Sitemap status from GSC
print("\n=== Sitemaps registered in GSC ===")
r = requests.get(f"https://www.googleapis.com/webmasters/v3/sites/{requests.utils.quote(site, safe='')}/sitemaps", headers=H, timeout=30)
if r.status_code == 200:
    for s in r.json().get("sitemap", []):
        print(f"  {s.get('path')}  | lastDownloaded: {s.get('lastDownloaded','?')} | pending: {s.get('isPending','?')} | errors: {s.get('isDownloaded', '?')}")
else:
    print(f"Error {r.status_code}: {r.text[:200]}")
