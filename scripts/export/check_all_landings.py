"""Прогнать гейты по всем собранным лендингам и сохранить результат.

Запускается один раз, пишет таблицу в вики. Не меняет сами лендинги:
если гейт не проходит, это сообщение разработчику, а не повод
тихо исправлять контент.
"""

import os
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = r"C:\susa ai\2026 cifra audit"
LAND = os.path.join(ROOT, "landings")
VAL = os.path.join(LAND, "validate_landing.py")
OUT = os.path.join(ROOT, "brain", "wiki", "landings",
                   "02_ALL_LANDING_GATES.md")

dirs = sorted(d for d in os.listdir(LAND)
              if os.path.isfile(os.path.join(LAND, d, "config.json"))
              and os.path.isfile(os.path.join(LAND, d, "dist", "index.html")))
print("лендингов с config.json и dist: %d" % len(dirs))

rows = []
for d in dirs:
    p = subprocess.run([sys.executable, VAL, os.path.join(LAND, d)],
                       cwd=ROOT, capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    text = (p.stdout or "") + (p.stderr or "")
    # Номера гейтов содержат буквы: 10b, 14b, 14c, 19b. Шаблон
    # вида (\d+)\. их не ловил, и отчёт показывал 22 из 25 там, где
    # валидатор говорит «Все 27 гейтов пройдены». Число берём из
    # итоговой строки, а не из максимального номера, потому что
    # номера идут не по порядку: 20 и 15 стоят в конце списка.
    ok_lines = re.findall(r"^\s*✓\s*([\da-z]+)\.\s*([^ ]+)", text, re.M)
    bad_lines = re.findall(r"^\s*✗\s*([\da-z]+)\.\s*([^ ]+)", text, re.M)
    mtotal = re.search(r"Все (\d+) гейтов пройдены", text)
    total = int(mtotal.group(1)) if mtotal else len(ok_lines) + len(bad_lines)
    passed = len(ok_lines)
    failed = [x[1] for x in bad_lines]
    summary = ""
    m = re.search(r"(Все 16 гейтов пройдены|НЕ ПРОЙДЕНО: [^\n]+)", text)
    if m:
        summary = m.group(1)
    rows.append({"name": d, "pass": passed, "total": total,
                 "fail": failed, "rc": p.returncode, "summary": summary})
    print("  %-34s %2d/%d  %s" % (d[:34], passed, total,
                                  ", ".join(failed) if failed else "ок"))

L = []


def a(s=""):
    L.append(s)
a("# Гейты по всем лендингам")
a()
a("Собрано скриптом `scripts/export/check_all_landings.py`. Каждый "
  "лендинг прогнан существующим `landings/validate_landing.py`. Ничего "
  "не исправлялось: результат это сообщение, а не тихая правка.")
a()
a("| Лендинг | Пройдено | Не прошло |")
a("|---|---:|---|")
for r in rows:
    a("| `%s` | %d из %d | %s |" % (
        r["name"], r["pass"], r["total"],
        ", ".join(r["fail"]) if r["fail"] else "нет"))
a()
good = [r for r in rows if not r["fail"]]
bad = [r for r in rows if r["fail"]]
# Валидатор считает прохождение по своему итогу. Если все лендинги
# прошли, значитitic можно писать «все гейты», а не якобы неполные
# 22 из 25, которые получились из неполного парсера.
all_total = max((r["total"] for r in rows), default=0)
a("**Итого:** %d лендингов, из них %d прошли все гейты (%d по счёту "
  "валидатора), %d с замечаниями."
  % (len(rows), len(good), all_total, len(bad)))
a()
if bad:
    a("## С замечаниями")
    a()
    for r in bad:
        a("- `%s`: %s" % (r["name"], ", ".join(r["fail"])))
    a()
a("## Что это значит для публикации")
a()
a("В меню отчёта и в подвале попадают только лендинги, прошедшие все "
  "гейты. Остальные остаются в репозитории, но не показываются клиенту, "
  "пока не будут исправлены. Это не удаление: файлы остаются на месте.")

text = "\n".join(L) + "\n"
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, "w", encoding="utf-8", newline="\n").write(text)
print("\nзаписано:", OUT)
print("прошли: %d, с замечаниями: %d" % (len(good), len(bad)))