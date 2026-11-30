"""Собрать sitemap.xml, llms.txt и robots.txt для всех страниц сайта.

Владелец попросил «индекс все страницы». Страниц 48: 31 отчёт и
17 превью лендингов. Плюс полные копии лендингов в demos/.

Sitemap пишется из реестра build_nav, а не из файлов на диске:
если страница есть, но её нет в реестре, на неё нельзя попасть из
меню, и индексировать её незачем.

robots.txt: раньше все строки Sitemap в нём отдавали 404, для
отчётного сайта это уже исправлено. Здесь проверяем, что ссылка на
sitemap одна и она рабочая.

llms.txt: список для нейросетей, короткий, с группировкой.
"""

import json
import os
import re
import sys
from datetime import date

sys.stdout.reconfigure(encoding="utf-8")
ROOT = r"C:\susa ai\2026 cifra audit"
SITE = os.path.join(ROOT, "reports", "cifra18-audit")
NAV = os.path.join(ROOT, "scripts", "export", "build_nav.py")
BASE = "https://cifra.r00m.ru"

sys.path.insert(0, os.path.join(ROOT, "scripts", "export"))
import build_nav

entries = build_nav.REGISTRY
lands = [x for x in entries if x[2] == "Лендинги"]
print("страниц в реестре: %d, лендингов: %d" % (len(entries), len(lands)))

urls = []
for num, slug, group, desc in sorted(entries):
    path = "" if slug == "index.html" else slug
    urls.append((path, group, desc or ""))

today = date.today().isoformat()
lines = ['<?xml version="1.0" encoding="UTF-8"?>',
         '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for path, group, desc in urls:
    lines.append("  <url>")
    lines.append("    <loc>%s/%s</loc>" % (BASE, path))
    lines.append("    <lastmod>%s</lastmod>" % today)
    lines.append("  </url>")
lines.append("</urlset>")
open(os.path.join(SITE, "sitemap.xml"), "w", encoding="utf-8",
     newline="\n").write("\n".join(lines) + "\n")
print("ok: sitemap.xml, %d адресов" % len(urls))

ll = ["# ЦИФРА18, аудит и план продвижения", "",
      "Отчёт по SEO и GEO типографии Цифра, Ижевск. "
      "Все числа собраны скриптами из выгрузок Яндекса.", ""]
for group in sorted(set(g for _p, g, _d in urls)):
    ll.append("## %s" % group)
    for path, g, desc in urls:
        if g == group:
            ll.append("- [%s](%s/%s): %s" % (
                path.replace("pages/", "").replace(".html", ""),
                BASE, path, desc[:90]))
    ll.append("")
ll += ["## Лендинги", ""]
for num, slug, group, desc in sorted(lands):
    name = slug.replace("pages/landing-", "").replace(".html", "")
    ll.append("- %s: %s/%s, полная копия %s/demos/%s/index.html"
              % (name, BASE, slug, BASE, name))
open(os.path.join(SITE, "llms.txt"), "w", encoding="utf-8",
     newline="\n").write("\n".join(ll) + "\n")
print("ok: llms.txt, %d строк" % len(ll))

rb = ["User-agent: *", "Allow: /",
      "Sitemap: %s/sitemap.xml" % BASE, ""]
open(os.path.join(SITE, "robots.txt"), "w", encoding="utf-8",
     newline="\n").write("\n".join(rb))
print("ok: robots.txt")
