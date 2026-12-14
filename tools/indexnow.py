"""Tells IndexNow search engines (Bing, which ChatGPT search and Copilot use, plus Yandex, Naver and Seznam) that
pages changed, so they're crawled within hours instead of weeks. Run after a deploy is live:
    python3 tools/indexnow.py            every URL in sitemap.xml
    python3 tools/indexnow.py /blog/x    only the paths given
The key lives in tools/indexnow_key, and ogbon.com/<key>.txt proves the site is ours."""
import json, pathlib, re, sys, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
KEY = (ROOT / "tools/indexnow_key").read_text().strip()
urls = [f"https://ogbon.com{p}" for p in sys.argv[1:]] or re.findall(r"<loc>([^<]+)</loc>", (ROOT / "sitemap.xml").read_text())
req = urllib.request.Request("https://api.indexnow.org/indexnow", method="POST",
                             data=json.dumps({"host": "ogbon.com", "key": KEY, "keyLocation": f"https://ogbon.com/{KEY}.txt",
                                              "urlList": urls}).encode(),
                             headers={"Content-Type": "application/json; charset=utf-8"})
with urllib.request.urlopen(req, timeout=30) as r:
    print(r.status, f"{len(urls)} URLs sent")
