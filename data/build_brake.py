# -*- coding: utf-8 -*-
"""「ブレーキ」の記事を8言語で作り、入口のリンク・サイトマップ・llms.txt に足す。何度走らせても同じ。
Usage: python3 -I data/build_brake.py SITE_DIR"""
import os, re, sys, runpy, json, html

site = sys.argv[1] if len(sys.argv) > 1 else "."
here = os.path.dirname(os.path.abspath(__file__))
T = {}
for n in ("brake_text.py", "brake_text2.py", "brake_text3.py", "brake_text4.py"):
    T.update(runpy.run_path(os.path.join(here, n))["T"])
BASE = "https://nainoko77-ops.github.io/"
ORDER = [("ja", "ja", "日本語", "betsu/brake.html"), ("en", "en", "English", "en/brake.html"), ("zh", "zh-Hans", "简体中文", "zh/brake.html"),
         ("ko", "ko", "한국어", "ko/brake.html"), ("es", "es", "Español", "es/brake.html"), ("pt", "pt", "Português", "pt/brake.html"),
         ("fr", "fr", "Français", "fr/brake.html"), ("hi", "hi", "हिन्दी", "hi/brake.html")]
SRC = ["https://psy.miami.edu/faculty/ccarver/bisbas.html", "https://pubmed.ncbi.nlm.nih.gov/3612492/",
       "https://cancercontrol.cancer.gov/brp/research/constructs/implementation-intentions",
       "https://www.kokusen.go.jp/soudan_now/data/coolingoff.html", "https://www.apa.org/topics/research/multitasking",
       "https://en.wikipedia.org/wiki/Reinforcement_sensitivity_theory"]
ref = open(os.path.join(site, "betsu/shiawase.html"), encoding="utf-8").read()
fonts = "".join(re.findall(r'<link[^>]+fonts\.g[^>]+>\n?', ref))
style = "".join(re.findall(r"<style>.*?</style>", ref, re.S))
AUTO = ('<script>(function(){try{if(localStorage.getItem("hfn-lang"))return;var u=navigator.userAgent||"";if(navigator.webdriver||/bot|crawl|spider|slurp|lighthouse|preview|headless/i.test(u))return;'
        'var l=((navigator.languages&&navigator.languages[0])||navigator.language||"ja").toLowerCase();if(l.indexOf("ja")===0)return;var p=l.slice(0,2);if(["zh","ko","es","pt","fr","hi"].indexOf(p)<0)p="en";'
        'location.replace("/"+p+"/brake.html"+location.search+location.hash)}catch(e){}})();</script>')
REMEMBER = '<script>document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest(".langs a");if(a){try{localStorage.setItem("hfn-lang",a.getAttribute("data-lang"))}catch(x){}}});</script>'
alt = "".join(f'<link rel="alternate" hreflang="{tag}" href="{BASE}{path}">' for _, tag, _, path in ORDER) + f'<link rel="alternate" hreflang="x-default" href="{BASE}betsu/brake.html">'
esc = lambda s: html.escape(s, quote=True)

for code, tag, name, path in ORDER:
    d = T[code]
    home = "/" if code == "ja" else f"/{code}/"
    langs = "".join(f'<a href="/{p}" lang="{tg}" hreflang="{tg}" data-lang="{c}"' + (' aria-current="true"' if c == code else "") + f'>{nm}</a>' for c, tg, nm, p in ORDER)
    secs = f'<section class="band sec"><div class="wrap"><h2>{d["learn"]}</h2><ul>' + "".join(f"<li>{x}</li>" for x in d["learns"]) + "</ul></div></section>\n"
    for i, (h, b) in enumerate(d["body"]):
        secs += f'<section class="band sec" id="s{i+1}"><div class="wrap"><details class="fold" open><summary><h2>{h}</h2></summary><div class="fold-body">\n{b}\n</div></details></div></section>\n'
    secs += f'<section class="band sec" id="src"><div class="wrap"><h2>{d["srch"]}</h2><ul>' + "".join(f'<li><a href="{u}" rel="noopener">{t}</a></li>' for t, u in zip(d["src"], SRC)) + "</ul></div></section>\n"
    ld = json.dumps({"@context": "https://schema.org", "@type": "Article", "headline": d["title"], "description": d["desc"], "inLanguage": tag,
                     "url": BASE + path, "datePublished": "2027-01-01", "dateModified": "2027-01-01"}, ensure_ascii=False)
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
MARK = "<!-- brake-link -->"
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
put("annai.html", f'<p class="intro"><a href="betsu/brake.html">▶ {T["ja"]["entry"]}</a></p>', '<p class="intro">確かめた事実とは分けて')
s = open(os.path.join(site, "ichiran.html"), encoding="utf-8").read()
first = re.search(r'<li>\s*<a href="kangae\.html"', s) or re.search(r'</main>', s)
put("ichiran.html", (f'<li><a href="betsu/brake.html">{T["ja"]["title"]}</a></li>' if first.group(0).startswith("<li") else f'<section class="band"><div class="wrap"><p><a href="betsu/brake.html">▶ {T["ja"]["entry"]}</a></p></div></section>'), first.group(0))

f = os.path.join(site, "sitemap.xml")
s = open(f, encoding="utf-8").read()
if "brake.html" not in s:
    links = "".join(f'<xhtml:link rel="alternate" hreflang="{tag}" href="{BASE}{p}"/>' for _, tag, _, p in ORDER)
    s = s.replace("</urlset>", "".join(f"  <url><loc>{BASE}{p}</loc><lastmod>2027-01-01</lastmod>{links}</url>\n" for _, _, _, p in ORDER) + "</urlset>")
    open(f, "w", encoding="utf-8", newline="\n").write(s)
f = os.path.join(site, "llms.txt")
s = open(f, encoding="utf-8").read()
if "brake.html" not in s:
    line = f'- [{T["ja"]["title"]}]({BASE}betsu/brake.html): {T["ja"]["desc"]}\n'
    i = s.find("- [幸せと脳のしくみ]")
    s = s[:i] + line + s[i:] if i >= 0 else s + line
    open(f, "w", encoding="utf-8", newline="").write(s)
print("built brake pages")
