# -*- coding: utf-8 -*-
"""「ぶつかりそうな人とは、話を広げない」を8言語で作り、入口・関連リンク・サイトマップ・llms.txt に足す。何度走らせても同じ。
Usage: python3 -I data/build_kyori.py SITE_DIR"""
import os, re, sys, runpy, json, html

site = sys.argv[1] if len(sys.argv) > 1 else "."
here = os.path.dirname(os.path.abspath(__file__))
T = {}
for n in ("kyori_text.py", "kyori_text2.py"):
    T.update(runpy.run_path(os.path.join(here, n))["T"])
BASE = "https://nainoko77-ops.github.io/"
ORDER = [("ja", "ja", "日本語", "betsu/kyori.html"), ("en", "en", "English", "en/kyori.html"), ("zh", "zh-Hans", "简体中文", "zh/kyori.html"),
         ("ko", "ko", "한국어", "ko/kyori.html"), ("es", "es", "Español", "es/kyori.html"), ("pt", "pt", "Português", "pt/kyori.html"),
         ("fr", "fr", "Français", "fr/kyori.html"), ("hi", "hi", "हिन्दी", "hi/kyori.html")]
SRC = ["https://helda.helsinki.fi/server/api/core/bitstreams/e6ff30bd-64bb-47fe-b87a-0be781d2a268/content",
       "https://www.psypost.org/study-sociable-makes-tired-even-youre-extraverted/",
       "https://web.mit.edu/curhan/www/docs/Articles/15341_Readings/Group_Performance/DeDreu_%26_Weingart_2003_Task_versus_Relationship_Conflict.pdf"]
BRAKE = {"ja": "ブレーキの記事", "en": "the article on brakes", "zh": "关于“刹车”的文章", "ko": "브레이크에 관한 글", "es": "el artículo sobre los frenos",
         "pt": "o artigo sobre os freios", "fr": "l’article sur les freins", "hi": "ब्रेक वाले लेख"}
SOUDAN = {"ja": "ひとりで抱えきれないときの相談先", "en": "the list of places to get help (in Japanese, for Japan)",
          "zh": "独自承受不了时的咨询窗口（日语，面向日本）", "ko": "혼자 감당하기 어려울 때의 상담 창구(일본어, 일본 내 창구)",
          "es": "la lista de lugares donde pedir ayuda (en japonés, para Japón)", "pt": "a lista de lugares para pedir ajuda (em japonês, para o Japão)",
          "fr": "la liste des lieux où demander de l’aide (en japonais, pour le Japon)", "hi": "मदद मिलने की जगहों की सूची (जापानी भाषा में, जापान के लिए)"}
ref = open(os.path.join(site, "betsu/shiawase.html"), encoding="utf-8").read()
fonts = "".join(re.findall(r'<link[^>]+fonts\.g[^>]+>\n?', ref))
style = "".join(re.findall(r"<style>.*?</style>", ref, re.S))
AUTO = ('<script>(function(){try{if(localStorage.getItem("hfn-lang"))return;var u=navigator.userAgent||"";if(navigator.webdriver||/bot|crawl|spider|slurp|lighthouse|preview|headless/i.test(u))return;'
        'var l=((navigator.languages&&navigator.languages[0])||navigator.language||"ja").toLowerCase();if(l.indexOf("ja")===0)return;var p=l.slice(0,2);if(["zh","ko","es","pt","fr","hi"].indexOf(p)<0)p="en";'
        'location.replace("/"+p+"/kyori.html"+location.search+location.hash)}catch(e){}})();</script>')
REMEMBER = '<script>document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest(".langs a");if(a){try{localStorage.setItem("hfn-lang",a.getAttribute("data-lang"))}catch(x){}}});</script>'
alt = "".join(f'<link rel="alternate" hreflang="{tag}" href="{BASE}{path}">' for _, tag, _, path in ORDER) + f'<link rel="alternate" hreflang="x-default" href="{BASE}betsu/kyori.html">'
esc = lambda s: html.escape(s, quote=True)

for code, tag, name, path in ORDER:
    d = T[code]
    home = "/" if code == "ja" else f"/{code}/"
    langs = "".join(f'<a href="/{p}" lang="{tg}" hreflang="{tg}" data-lang="{c}"' + (' aria-current="true"' if c == code else "") + f'>{nm}</a>' for c, tg, nm, p in ORDER)
    secs = f'<section class="band sec"><div class="wrap"><h2>{d["learn"]}</h2><p>' + d["intro"] + '</p><ul>' + "".join(f"<li>{x}</li>" for x in d["learns"]) + "</ul></div></section>\n"
    brake = "/betsu/brake.html" if code == "ja" else f"/{code}/brake.html"
    for i, (h, b) in enumerate(d["body"]):
        b = b.replace("{brake}", f'<a href="{brake}">{BRAKE[code]}</a>').replace("{soudan}", f'<a href="/betsu/furimawasarenai.html#soudan">{SOUDAN[code]}</a>')
        secs += f'<section class="band sec" id="s{i+1}"><div class="wrap"><details class="fold" open><summary><h2>{h}</h2></summary><div class="fold-body">\n{b}\n</div></details></div></section>\n'
    secs += f'<section class="band sec" id="src"><div class="wrap"><h2>{d["srch"]}</h2><ul>' + "".join(f'<li><a href="{u}" rel="noopener">{t}</a></li>' for t, u in zip(d["src"], SRC)) + "</ul></div></section>\n"
    ld = json.dumps({"@context": "https://schema.org", "@type": "Article", "headline": d["title"], "description": d["desc"], "inLanguage": tag,
                     "url": BASE + path, "datePublished": "2027-01-02", "dateModified": "2027-01-02"}, ensure_ascii=False)
    page = f"""<!DOCTYPE html>
<html lang="{tag}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{AUTO if code == "ja" else ""}
<title>{esc(d["title"])}｜{d["site"]}</title>
<meta name="description" content="{esc(d["desc"])}">
<meta name="robots" content="index,follow">
<link rel="canonical" href="{BASE}{path}">
{alt}
<meta property="og:type" content="article">
<meta property="og:site_name" content="はじめて福業ナビ">
<meta property="og:title" content="{esc(d["title"])}">
<meta property="og:description" content="{esc(d["desc"])}">
<meta property="og:url" content="{BASE}{path}">
<meta name="theme-color" content="#ffffff">
<script type="application/ld+json">{ld}</script>
{fonts}{style}
<style>.langs{{display:flex;flex-wrap:wrap;justify-content:flex-end;gap:6px;margin:0 0 10px}}.langs a{{font-size:14px;line-height:1;padding:7px 10px;border:2px solid var(--ink);color:var(--ink);border-radius:8px;text-decoration:none}}.langs a[aria-current]{{background:var(--ink);color:var(--bg)}}h1{{font-size:clamp(26px,5vw,42px)}}.sec .wrap{{max-width:760px}}body{{overflow-wrap:anywhere}}</style>
</head>
<body>
<header class="band"><div class="wrap">
<nav class="langs" aria-label="Language" style="position:static;background:none;border:0">{langs}</nav>
<a class="tab" href="{home}" style="text-decoration:none">{d["site"]}</a>
<h1>{d["title"]}</h1>
<p class="meta">{d["checked"]}</p>
</div></header>
<main>
{secs}<section class="band"><div class="wrap"><p><a href="{home}">← {d["top"]}</a></p></div></section>
</main>
{REMEMBER}
</body>
</html>
"""
    os.makedirs(os.path.dirname(os.path.join(site, path)), exist_ok=True)
    open(os.path.join(site, path), "w", encoding="utf-8", newline="\n").write(page)

# 入口のリンク（トップ8つ・安全の案内・ページの一覧）
MARK = "<!-- kyori-link -->"
def put(file, block, before):
    f = os.path.join(site, file)
    s = open(f, encoding="utf-8", newline="").read()
    if MARK in s:
        return
    i = s.find(before[0]) if isinstance(before, tuple) else s.find(before)
    assert i >= 0, (file, before)
    s = s[:i] + MARK + block + "\n" + s[i:]
    open(f, "w", encoding="utf-8", newline="").write(s)

for code, tag, name, path in ORDER:
    f = "index.html" if code == "ja" else f"{code}/index.html"
    put(f, f'<p class="sd-entry"><a href="/{path}">▶ {T[code]["entry"]}</a></p>', ('<div class="map">',))
s = open(os.path.join(site, "ichiran.html"), encoding="utf-8").read()
first = re.search(r'<li>\s*<a href="kangae\.html"', s) or re.search(r'</main>', s)
put("ichiran.html", (f'<li><a href="betsu/kyori.html">{T["ja"]["title"]}</a></li>' if first.group(0).startswith("<li") else f'<section class="band"><div class="wrap"><p><a href="betsu/kyori.html">▶ {T["ja"]["entry"]}</a></p></div></section>'), first.group(0))

f = os.path.join(site, "kangae.html")
s = open(f, encoding="utf-8", newline="").read()
if "betsu/kyori.html" not in s:
    rel = f'<p class="asknote">{T["ja"]["rel"]}：<a href="betsu/kyori.html">{T["ja"]["title"]}</a></p>'
    for n in ("12", "18"):
        i = s.index(f'<details class="ask"><summary>{n}. ')
        j = s.index("</details>", i)
        s = s[:j] + rel + s[j:]
    open(f, "w", encoding="utf-8", newline="").write(s)
f = os.path.join(site, "sitemap.xml")
s = open(f, encoding="utf-8").read()
if "kyori.html" not in s:
    links = "".join(f'<xhtml:link rel="alternate" hreflang="{tag}" href="{BASE}{p}"/>' for _, tag, _, p in ORDER)
    s = s.replace("</urlset>", "".join(f"  <url><loc>{BASE}{p}</loc><lastmod>2027-01-02</lastmod>{links}</url>\n" for _, _, _, p in ORDER) + "</urlset>")
    open(f, "w", encoding="utf-8", newline="\n").write(s)
f = os.path.join(site, "llms.txt")
s = open(f, encoding="utf-8").read()
if "kyori.html" not in s:
    line = f'- [{T["ja"]["title"]}]({BASE}betsu/kyori.html): {T["ja"]["desc"]}\n'
    i = s.find("- [幸せと脳のしくみ]")
    s = s[:i] + line + s[i:] if i >= 0 else s + line
    open(f, "w", encoding="utf-8", newline="").write(s)
print("built kyori pages")
