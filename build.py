#!/usr/bin/env python3
"""たてぶえチェックの公開ページ（ja と en）を作る。python3 build.py で全ページを書き出す。"""
import json
import os
from PIL import Image

BASE = "https://tatebuecheck.process-craft-ai.com"
APP_STORE = "https://apps.apple.com/jp/app/id6842748142"
MAIL = "rintaro.sakino@process-craft-ai.com"
ICON = os.path.expanduser("~/tatebue-check/art/icon-1024.png")
UPDATED = {"ja": "2026年11月16日", "en": "November 16, 2026"}

T = {
    "ja": {
        "name": "たてぶえチェック", "home": "/", "lang": "ja",
        "tagline": "リコーダーのテスト練習",
        "desc": "たてぶえチェックは、吹いたリコーダーの音を聞いて、どの穴がすき間か・息が強すぎたかまで言い当てる iPhone アプリです。学校で習う順に1音ずつ合格し、曲をテスト本番のように通して直す所を3つ返します。",
        "nav": [("index.html", "トップ"), ("support.html", "サポート"), ("privacy.html", "プライバシー"), ("terms.html", "利用規約")],
        "other": ("en/", "English"),
    },
    "en": {
        "name": "Tatebue", "home": "/en/", "lang": "en",
        "tagline": "Recorder Test Prep",
        "desc": "Tatebue listens to your recorder and tells you why a note went wrong — which hole is leaking, or whether you blew too hard. Pass notes one by one in the order schools teach, then do a full test run and get the three things to fix.",
        "nav": [("index.html", "Home"), ("support.html", "Support"), ("privacy.html", "Privacy"), ("terms.html", "Terms")],
        "other": ("../", "日本語"),
    },
}

CSS = """
:root{--bg:#F3F6FB;--ink:#2B2530;--sub:#6B6270;--enji:#8E2C48;--card:#fff;--line:#DCE2EC;--pink:#F06A8C}
@media(prefers-color-scheme:dark){:root{--bg:#1B1620;--ink:#F1EAF0;--sub:#B8ADB8;--enji:#E58AA3;--card:#2A2230;--line:#3A3036}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font-family:-apple-system,"Hiragino Sans","Hiragino Maru Gothic ProN",sans-serif;line-height:1.8}
main{max-width:720px;margin:0 auto;padding:24px 20px 64px}header{display:flex;align-items:center;gap:12px;margin-bottom:8px}
header img{width:56px;height:56px;border-radius:13px}header a{color:inherit;text-decoration:none}h1{font-size:1.6rem;margin:0}
.tag{color:var(--sub);margin:0}nav{display:flex;flex-wrap:wrap;gap:14px;margin:12px 0 28px;font-size:.95rem}nav a,a{color:var(--enji)}
section{background:var(--card);border-radius:18px;padding:20px 22px;margin:16px 0}h2{font-size:1.15rem;margin:.2em 0 .5em}
h3{font-size:1rem;margin:1.2em 0 .3em}ul{padding-left:1.2em}footer{color:var(--sub);font-size:.85rem;margin-top:32px}
.lead{font-size:1.1rem}.store{display:inline-block;background:var(--enji);color:#fff;border-radius:12px;padding:10px 18px;text-decoration:none;font-weight:600}@media(prefers-color-scheme:dark){.store{color:#1B1620}}.price{border-left:4px solid var(--pink);padding-left:12px}
"""


def head(lang, page, title, description):
    t = T[lang]
    prefix = "" if lang == "ja" else "en/"
    url = f"{BASE}/{prefix}{'' if page == 'index.html' else page}"
    up = "" if lang == "ja" else "../"
    alt = {"ja": f"{BASE}/{'' if page == 'index.html' else page}", "en": f"{BASE}/en/{'' if page == 'index.html' else page}"}
    ld = ""
    if page == "index.html":
        ld = "\n  <script type=\"application/ld+json\">\n" + json.dumps(jsonld(lang, url), ensure_ascii=False, indent=2) + "\n  </script>"
    return f"""<!doctype html>
<html lang="{t['lang']}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <link rel="canonical" href="{url}">
  <link rel="alternate" hreflang="ja" href="{alt['ja']}">
  <link rel="alternate" hreflang="en" href="{alt['en']}">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="{t['name']}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{BASE}/icon-512.png">
  <meta name="twitter:card" content="summary">
  <link rel="icon" href="{up}favicon.ico" sizes="48x48">
  <link rel="icon" type="image/png" sizes="192x192" href="{up}icon-192.png">
  <link rel="apple-touch-icon" href="{up}apple-touch-icon.png">
  <style>{CSS}</style>{ld}
</head>
<body>
<main>
  <header><a href="{up}{'' if lang == 'ja' else 'en/'}"><img src="{up}icon-192.png" alt=""></a>
    <div><h1><a href="{up}{'' if lang == 'ja' else 'en/'}">{t['name']}</a></h1><p class="tag">{t['tagline']}</p></div></header>
  <nav>{''.join(f'<a href="{href}">{label}</a>' for href, label in t['nav'])}<a href="{t['other'][0]}{'' if page == 'index.html' else page}">{t['other'][1]}</a></nav>
"""


def jsonld(lang, url):
    t = T[lang]
    return {"@context": "https://schema.org", "@graph": [
        {"@type": "WebSite", "@id": f"{url}#website", "name": t["name"],
         "alternateName": ["たてぶえチェック", "Tatebue", "Tatebue: Recorder Test Prep", "タテブエチェック"],
         "url": url, "inLanguage": lang},
        {"@type": "MobileApplication", "name": t["name"], "operatingSystem": "iOS",
         "applicationCategory": "EducationalApplication", "description": t["desc"], "url": url,
         "installUrl": APP_STORE, "sameAs": [APP_STORE],
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "JPY"}},
    ]}


def foot(lang):
    year = "© 2026 Process Craft AI"
    return f"  <footer>{year}</footer>\n</main>\n</body>\n</html>\n"


def write(lang, page, title, description, body):
    folder = "." if lang == "ja" else "en"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, page), "w") as f:
        f.write(head(lang, page, title, description) + body + foot(lang))


def icons():
    img = Image.open(ICON).convert("RGB")
    img.resize((180, 180), Image.LANCZOS).save("apple-touch-icon.png")
    img.resize((192, 192), Image.LANCZOS).save("icon-192.png")
    img.resize((512, 512), Image.LANCZOS).save("icon-512.png")
    img.save("favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])


def seo_files():
    pages = ["", "support.html", "privacy.html", "terms.html"]
    urls = [f"{BASE}/{p}" for p in pages] + [f"{BASE}/en/{p}" for p in pages]
    with open("sitemap.xml", "w") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
        f.writelines(f"  <url><loc>{u}</loc></url>\n" for u in urls)
        f.write("</urlset>\n")
    with open("robots.txt", "w") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")


if __name__ == "__main__":
    from pages import PAGES
    icons()
    for lang, page, title, description, body in PAGES:
        write(lang, page, title, description, body)
    seo_files()
    open(".nojekyll", "w").close()
    print("できました")
