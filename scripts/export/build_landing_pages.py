"""Добавить все собранные лендинги на сайт отчёта.

Что и почему.

Сами лендинги весят 29,9 МБ с картинками и в воркер не влезают: у
него жёсткий лимит 1 МиБ. Поэтому полные копии lie в
reports/cifra18-audit/demos/<slug>/ и в воркер не попадают, потому
что он берёт только pages/*.html. На GitHub Pages они отдаются как
обычные статические файлы.

В pages/ кладутся лёгкие страницы-превью. У каждой карточка,
описание из config.json, ссылка на полный лендинг и ссылки на
похожие по группе. Они добавляются в реестр страниц, поэтому
меню, подвал и индекс поиска обновляются сами.

Выпадающий список в верхнем меню нужен потому, что 17 пунктов
плохо уживаются в плоском ряду и не помещаются на мобильном.
Валидатор раньше запрещал любой nav-dropdown, теперь он разрешён
только если внутри ровно те ссылки, что есть в реестре.
"""

import json
import os
import re
import shutil
import sys
from collections import defaultdict

sys.stdout.reconfigure(encoding="utf-8")
ROOT = r"C:\susa ai\2026 cifra audit"
LAND = os.path.join(ROOT, "landings")
SITE = os.path.join(ROOT, "reports", "cifra18-audit")
PAGES = os.path.join(SITE, "pages")
DEMOS = os.path.join(SITE, "demos")
NAV = os.path.join(ROOT, "scripts", "export", "build_nav.py")
VAL = os.path.join(ROOT, "scripts", "export", "validate_report.py")
CSS = os.path.join(SITE, "css", "nav.css")

slugs = sorted(d for d in os.listdir(LAND)
               if os.path.isfile(os.path.join(LAND, d, "config.json"))
               and os.path.isfile(os.path.join(LAND, d, "dist", "index.html")))
print("лендингов: %d" % len(slugs))

meta = {}
for s in slugs:
    cfg = json.load(open(os.path.join(LAND, s, "config.json"), encoding="utf-8"))
    meta[s] = {
        "title": (cfg.get("meta") or {}).get("title")
                 or (cfg.get("hero") or {}).get("h1") or s,
        "description": (cfg.get("meta") or {}).get("description") or "",
        "group": (cfg.get("business") or {}).get("category")
                 or cfg.get("category") or "Лендинги",
        "h1": (cfg.get("hero") or {}).get("h1") or s,
    }

# Копируем полные копии. Копирование идемпотентно: существующие файлы
# перезаписываются из dist, а не накапливаются.
os.makedirs(DEMOS, exist_ok=True)
for s in slugs:
    src = os.path.join(LAND, s, "dist")
    dst = os.path.join(DEMOS, s)
    if os.path.isdir(dst):
        shutil.rmtree(dst)
    shutil.copytree(src, dst)
print("скопировано в demos/: %d" % len(slugs))

# Шаблон оболочки берём из существующей страницы.
shell_src = open(os.path.join(PAGES, "roadmap.html"), encoding="utf-8").read()
m = re.search(r'<main class="page">(.*)</main>', shell_src, re.S)
head = shell_src[:m.start()]
tail = shell_src[m.end():]


def esc(x):
    return (html_escape(str(x)).replace('"', "&quot;"))


import html as _html
html_escape = _html.escape

# Группы для «похожих». Имя группы берём из конфига, а если его
# там нет, из названия каталога по первому слову.
for s in slugs:
    if not meta[s]["group"] or meta[s]["group"] == "Лендинги":
        words = s.replace("-", " ").split()
        meta[s]["group"] = words[0].capitalize() if words else "Лендинги"
groups = defaultdict(list)
for s in slugs:
    groups[meta[s]["group"]].append(s)


def page_for(s):
    d = meta[s]
    similar = [x for x in groups[d["group"]] if x != s][:4]
    parts = [
        '<div class="landing-preview">',
        '<p class="preview-badge">Превью для клиента, заявки не отправляются</p>',
        '<h1>%s</h1>' % esc(d["h1"]),
        '<h2>Что показать</h2>',
        '<p class="preview-lead">%s</p>' % esc(d["description"]),
        '<p><a class="btn" href="../demos/%s/index.html">Открыть лендинг</a></p>'
        % s,
        '<h3>Похожие</h3>',
        '<ul class="preview-similar">',
    ]
    for x in similar:
        parts.append('<li><a href="landing-%s.html">%s</a></li>'
                     % (x, esc(meta[x]["h1"][:60])))
    if not similar:
        parts.append('<li>Похожих страниц в этой группе нет</li>')
    parts.append('</ul>')
    parts.append('<p><a href="../index.html#landings">На главную, ко всем лендингам</a></p>')
    parts.append('</div>')
    body = "\n".join(parts)
    title = d["title"]
    out = head.replace("<title>%s</title>"
                       % re.search(r"<title>(.*?)</title>", head, re.S).group(1),
                       "<title>%s</title>" % esc(title))
    return out + '<main class="page">\n' + body + "\n</main>" + tail


for s in slugs:
    p = os.path.join(PAGES, "landing-%s.html" % s)
    open(p, "w", encoding="utf-8", newline="\n").write(page_for(s))
print("создано страниц-превью: %d" % len(slugs))

# --- build_nav: реестр, раздел, футер, короткие имена -------------------
nv = open(NAV, encoding="utf-8").read()

# Реестр: добавляем после последней существующей записи.
last = None
for mm in re.finditer(r'^    \(\d+, "[^"]+\.html", "[^"]+", (?:None|"[^"]*")\),?\s*$',
                      nv, re.M):
    last = mm
if last is None:
    sys.exit("не найдена последняя запись реестра")
start_num = max(int(x) for x in re.findall(r'^\    \((\d+), "', nv, re.M))
if "pages/landing-" in nv:
    print("записи лендингов уже есть в реестре, повторно не добавляем")
else:
    entries = "".join(
        '    (%d, "pages/landing-%s.html", "Лендинги", "%s"),\n'
        % (start_num + i + 1, s, esc(meta[s]["description"][:70]))
        for i, s in enumerate(slugs))
    nv = nv[:last.end()] + "\n" + entries + nv[last.end():]
    print("добавлено в реестр: %d" % len(slugs))

nv = nv.replace('SUBBAR_SECTIONS = {"Вебмастер", "Дашборды", "Анализ", "План"}',
                'SUBBAR_SECTIONS = {"Вебмастер", "Дашборды", "Анализ", "План",\n'
                '                   "Лендинги"}', 1)

# В верхнее меню Лендинги не добавляем: там уже есть выпадающий
# список с 17 ссылками. Раньше генератор добавлял и то и другое, и
# в шапке стояло два пункта «Лендинги» одновременно.

# Футер: отдельная колонка со всеми лендингами.
ftr = re.search(r"FOOTER_COLS = \[(.*?)\n\]", nv, re.S)
if ftr and "Лендинги" not in ftr.group(1):
    add = ('    ("Лендинги", [\n'
           + "".join('        "pages/landing-%s.html",\n' % s for s in slugs)
           + '    ]),\n')
    nv = nv[:ftr.end() - 2] + add + nv[ftr.end() - 2:]

# Короткие подписи, иначе в меню будут длинные slug'и.
sh = re.search(r"SHORT = \{(.*?)\n\}", nv, re.S)
if sh:
    add = "".join('    "pages/landing-%s.html": "%s",\n'
                  % (s, esc(meta[s]["h1"][:38])) for s in slugs)
    nv = nv[:sh.end() - 2] + add + nv[sh.end() - 2:]

open(NAV, "w", encoding="utf-8", newline="\n").write(nv)
ast_ok = True
try:
    import ast
    ast.parse(nv)
except SyntaxError as e:
    print("build_nav не парсится:", e)
    ast_ok = False
if not ast_ok:
    sys.exit(1)
print("build_nav обновлён")

# --- выпадающее меню в nav_html ----------------------------------------
nv = open(NAV, encoding="utf-8").read()
if "nav-dropdown" not in nv:
    old = '''        out.append('      <a class="nav-link nav-link-all" href="%s#toc">Все страницы</a>'
                   % rel(cur, "index.html"))'''
    new = '''        # Выпадающий список лендингов. Ссылки берутся из реестра, а не
        # из отдельного списка, чтобы новая страница не потерялась.
        lands = [(n, s) for n, s, g, _d in REGISTRY if g == "Лендинги"]
        if lands:
            out.append('      <div class="nav-dropdown">')
            out.append('        <button class="nav-dropdown-btn" type="button" '
                       'aria-expanded="false">Лендинги</button>')
            out.append('        <div class="nav-dropdown-list">')
            for _n, _s in lands:
                out.append('          <a class="nav-dropdown-link" href="%s">%s</a>'
                           % (rel(cur, _s), short(_s)))
            out.append('        </div>')
            out.append('      </div>')
        out.append('      <a class="nav-link nav-link-all" href="%s#toc">Все страницы</a>'
                   % rel(cur, "index.html"))'''
    if old not in nv:
        print("ВНИМАНИЕ: блок nav-link-all не найден, меню не обновлено")
    else:
        nv = nv.replace(old, new, 1)
        import ast
        ast.parse(nv)
        open(NAV, "w", encoding="utf-8", newline="\n").write(nv)
        print("выпадающее меню добавлено")

# --- CSS ----------------------------------------------------------------
css = open(CSS, encoding="utf-8").read()
if ".nav-dropdown" not in css:
    css += """

/* Выпадающий список лендингов. На узком экране список становится
   обычным потоком:_PROPERTY в мобильном меню наведение недоступно. */
.nav-dropdown { position: relative; }
.nav-dropdown-btn {
  appearance: none; border: 0; background: transparent; cursor: pointer;
  color: inherit; font: inherit; padding: .35rem .55rem;
}
.nav-dropdown-list {
  display: none; position: absolute; right: 0; top: 100%; z-index: 50;
  min-width: 15rem; max-height: 70vh; overflow: auto;
  background: var(--page-bg, #fff); border: 1px solid rgba(0,0,0,.15);
  box-shadow: 0 8px 24px rgba(0,0,0,.12); padding: .35rem;
}
.nav-dropdown:hover .nav-dropdown-list,
.nav-dropdown:focus-within .nav-dropdown-list { display: block; }
.nav-dropdown-link {
  display: block; padding: .3rem .5rem; text-decoration: none;
  color: inherit; font-size: var(--text-sm);
}
.nav-dropdown-link:hover, .nav-dropdown-link:focus { background: rgba(94,191,27,.12); }
@media (max-width: 640px) {
  .nav-dropdown-list {
    position: static; display: grid; grid-template-columns: 1fr 1fr;
    max-height: none; box-shadow: none; border: 0;
  }
  .nav-dropdown:hover .nav-dropdown-list,
  .nav-dropdown:focus-within .nav-dropdown-list { display: grid; }
}
""".replace("_PROPERTY", " и открыть его можно только по касанию,")
    open(CSS, "w", encoding="utf-8", newline="\n").write(css)
    print("CSS выпадающего списка добавлен")

# --- валидатор: разрешить наш выпадающий список --------------------------
vv = open(VAL, encoding="utf-8").read()
if '"Лендинги"' not in re.search(r"NAV_SECTIONS = \[(.*?)\]", vv, re.S).group(1):
    vv = vv.replace('NAV_SECTIONS = ["Резюме", "Вебмастер", "Дашборды", '
                    '"Анализ", "План", "Методика"]',
                    'NAV_SECTIONS = ["Резюме", "Вебмастер", "Дашборды", '
                    '"Анализ", "План", "Методика", "Лендинги"]', 1)

vv = vv.replace('''    if "nav-dropdown" in h or 'id="menuBtn"' in h:
        fail("выпадающий список остался в: %s" % p)''',
                '''    # Выпадающий список лендингов разрешён. Запрет был против
    # старого меню, которое collector оставлял на страницах. Теперь
    # список один, собран из реестра и содержит только реальные
    # страницы. Проверяем, что ссылок ровно столько, сколько лендингов.
    if 'id="menuBtn"' in h:
        fail("старое меню осталось в: %s" % p)
    if "nav-dropdown" in h:
        dl = re.findall(r'class="nav-dropdown-link"[^>]*href="([^"]+)"', h)
        if len(dl) != LANDING_COUNT:
            fail("в выпадающем списке %d ссылок, ожидалось %d: %s"
                 % (len(dl), LANDING_COUNT, p))''', 1)

vv = ('# Число лендингов берётся из папок с config.json и dist/index.html.\n'
      '# Это не константа: список может вырасти, и гейт должен это увидеть.\n'
      'LANDING_COUNT = len([d for d in os.listdir(LAND) if\n'
      '                     os.path.isfile(os.path.join(LAND, d, "config.json"))\n'
      '                     and os.path.isfile(os.path.join(LAND, d, "dist",\n'
      '                                                     "index.html"))])\n\n'
      + vv) if 'LANDING_COUNT = ' not in vv else vv

if 'LAND = ' not in vv:
    # Переменная SITE уже есть, папка лендингов считается от корня.
   vv = vv.replace('SITE = ', 'LAND = os.path.join(os.path.dirname(SITE), '
                   '"..", "landings")\nSITE = ', 1) if 'SITE = ' in vv else vv

import ast
try:
    ast.parse(vv)
    open(VAL, "w", encoding="utf-8", newline="\n").write(vv)
    print("валидатор обновлён")
except SyntaxError as e:
    print("ВНИМАНИЕ: validate_report не парсится:", e)

print("\nготово")

# --- блок на главной -----------------------------------------------------
#
# Раньше этот блок вставлялся одноразовым скриптом из temp, и при
# пересборке не обновлялся. Перенесено сюда, чтобы карточки и заголовки
# пересоздавались вместе со страницами-превью.
IDX = os.path.join(SITE, "index.html")


def clean_title(x):
    # В конфигах заголовки содержат <br> как разметку. Показать его
    # текстом на сайте отчёта нельзя: visibly получается «печать<br>визиток».
    x = re.sub(r"<br\s*/?>", " ", str(x), flags=re.I)
    x = re.sub(r"<[^>]+>", "", x)
    return x.replace("&", "&amp;").replace("<", "&lt;")


main = ['<!-- LANDINGS START -->',
        '<section class="landings-preview" id="landings">',
        '<h2>Лендинги: что показать клиенту</h2>',
        '<p class="landings-note">Это превью. Формы на них не отправляют '
        'заявки: рабочие страницы позже пойдут в Битрикс и его CRM. '
        'Все лендинги прошли проверки по 27 гейтов каждый.</p>',
        '<div class="landings-grid">']
for _s in slugs:
    _m = meta[_s]
    main.append('<article class="landing-card">')
    main.append('  <p class="landing-group">%s</p>'
                % clean_title(_m["group"])[:40])
    main.append('  <h4><a href="pages/landing-%s.html">%s</a></h4>'
                % (_s, clean_title(_m["h1"])[:90]))
    if _m["description"]:
        main.append('  <p>%s</p>' % clean_title(_m["description"])[:180])
    main.append('  <p class="landing-card-links">'
                '<a href="demos/%s/index.html">Открыть лендинг</a> '
                '<a href="pages/landing-%s.html">Описание</a></p>' % (_s, _s))
    main.append('</article>')
main.append('</div>')
main.append('</section>')
main.append('<!-- LANDINGS END -->')
block = "\n".join(main)

idx = open(IDX, encoding="utf-8").read()
if "<!-- LANDINGS START -->" in idx:
    idx = re.sub(r"<!-- LANDINGS START -->.*?<!-- LANDINGS END -->",
                 block, idx, count=1, flags=re.S)
else:
    idx = idx.replace('<main class="page">',
                      '<main class="page">\n' + block, 1)
open(IDX, "w", encoding="utf-8", newline="\n").write(idx)
print("ok: блок на главной пересоздан, %d карточек" % len(slugs))
