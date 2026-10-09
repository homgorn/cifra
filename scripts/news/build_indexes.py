#!/usr/bin/env python3
"""
Генератор индексов вики новостей: brain/wiki/merch_news/.

Снимает ручную правку пяти INDEX.md из ежедневного промпта. Читает
фронтматтер статей и B2B-новостей, строит таблицы детерминированно.

Что делает:
  - brain/wiki/merch_news/INDEX.md          счётчики + последние материалы
  - brain/wiki/merch_news/articles/INDEX.md все GEO-статьи, свежие сверху
  - brain/wiki/merch_news/b2b/INDEX.md      все B2B-новости, свежие сверху
  - brain/wiki/merch_news/digests/INDEX.md  дайджесты, свежие сверху

Запуск:
    python scripts/news/build_indexes.py           # пересобрать
    python scripts/news/build_indexes.py --check   # только проверить, без записи
    python scripts/news/build_indexes.py --json    # состояние для отчёта

Код возврата: 0 - индексы совпадают с содержимым (или пересобраны),
1 - есть битые ссылки на несуществующие файлы.
"""

import argparse
import json
import re
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = Path(__file__).resolve().parents[2]
WIKI = ROOT / "brain" / "wiki" / "merch_news"
DIGEST_MIRROR = ROOT / "data" / "news" / "digest"
SOURCES_FILE = ROOT / "scripts" / "news" / "sources.json"

DATE_RE = re.compile(r"^(\d{4}-\d{2}-\d{2})")
FM_RE = re.compile(r"^---\s*\n(.*?)\n---", re.S)


def parse_frontmatter(text: str) -> dict:
    m = FM_RE.match(text)
    if not m:
        return {}
    out: dict = {}
    for line in m.group(1).splitlines():
        kv = re.match(r"^([A-Za-z_]+):\s*(.*)$", line.strip())
        if kv:
            out[kv.group(1)] = kv.group(2).strip().strip('"').strip("'")
    return out


def collect(folder: Path) -> list[dict]:
    """Собирает метаданные всех md-файлов папки, кроме INDEX.md."""
    if not folder.exists():
        return []
    rows: list[dict] = []
    for p in sorted(folder.glob("*.md")):
        if p.name == "INDEX.md":
            continue
        text = p.read_text(encoding="utf-8")
        fm = parse_frontmatter(text)
        date = fm.get("date") or (DATE_RE.match(p.stem).group(1) if DATE_RE.match(p.stem) else "")
        rows.append({
            "file": p.name,
            "date": date,
            "title": fm.get("title") or p.stem,
            "source": fm.get("source_name", ""),
            "status": fm.get("status", ""),
            "tags": fm.get("tags", ""),
            "url": fm.get("source_url", ""),
            "words": len(text.split()),
        })
    rows.sort(key=lambda r: (r["date"], r["file"]), reverse=True)
    return rows


def mirror_digests() -> list[str]:
    """Копирует дайджесты из data/news/digest в вики.

    Канон дайджеста живёт в data/news/digest (там его пишет fetch_news.py),
    но индекс вики ссылается на зеркало в brain/wiki/merch_news/digests,
    и validate_news.py проверяет именно его. Без копирования ссылка
    битая и гейт падает, поэтому зеркалит скрипт, а не человек.

    Перезапись файла того же имени безопасна: копия побайтовая из
    канона, расхождений быть не может.
    """
    if not DIGEST_MIRROR.exists():
        return []
    target_dir = WIKI / "digests"
    target_dir.mkdir(parents=True, exist_ok=True)
    mirrored: list[str] = []
    for p in sorted(DIGEST_MIRROR.glob("*.md")):
        if p.name == "INDEX.md":
            continue
        dst = target_dir / p.name
        payload = p.read_bytes()
        if not dst.exists() or dst.read_bytes() != payload:
            dst.write_bytes(payload)
            mirrored.append(p.name)
    return mirrored


def collect_digests() -> list[dict]:
    """Дайджесты берём из data/news/digest (там канон), зеркалим в вики."""
    src = DIGEST_MIRROR if DIGEST_MIRROR.exists() else (WIKI / "digests")
    if not src.exists():
        return []
    rows: list[dict] = []
    for p in sorted(src.glob("*.md")):
        if p.name == "INDEX.md":
            continue
        m = DATE_RE.match(p.stem)
        rows.append({"file": p.name, "date": m.group(1) if m else p.stem})
    rows.sort(key=lambda r: r["date"], reverse=True)
    return rows


def tags_human(raw: str) -> str:
    if not raw:
        return ""
    items = [t.strip() for t in raw.strip("[]").split(",") if t.strip()]
    return ", ".join(items[:4])


def render_articles_table(rows: list[dict]) -> str:
    out = ["| Дата | Статья | Источник | Теги |", "|---|---|---|---|"]
    for r in rows:
        out.append(
            f"| {r['date']} | [{r['title']}]({r['file']}) | "
            f"{r['source'] or 'нет'} | {tags_human(r['tags'])} |"
        )
    return "\n".join(out)


def render_b2b_table(rows: list[dict]) -> str:
    out = ["| Дата | Новость | Источник | Статус |", "|---|---|---|---|"]
    for r in rows:
        out.append(
            f"| {r['date']} | [{r['title']}]({r['file']}) | "
            f"{r['source'] or 'нет'} | {r['status'] or 'нет'} |"
        )
    return "\n".join(out)


def render_digest_table(rows: list[dict]) -> str:
    out = ["| Дата | Файл | Материалов |", "|---|---|---|"]
    for r in rows:
        n = ""
        p = DIGEST_MIRROR / r["file"]
        if p.exists():
            m = re.search(r"из них новых:\s*(\d+)", p.read_text(encoding="utf-8"))
            n = m.group(1) if m else ""
        out.append(f"| {r['date']} | [дайджест]({r['file']}) | {n or 'нет данных'} |")
    return "\n".join(out)


def source_count() -> int:
    if not SOURCES_FILE.exists():
        return 0
    try:
        return len(json.loads(SOURCES_FILE.read_text(encoding="utf-8")).get("sources", []))
    except Exception:
        return 0


def build_articles_index(rows: list[dict]) -> str:
    today = rows[0]["date"] if rows else "нет данных"
    return f"""# Индекс GEO-статей: мерч, промо, сувенирка

**Обновлён:** {today} · **Всего:** {len(rows)}

Статьи структурированы под цитирование нейросетями: answer-first абзацы
40-80 слов, блок «Коротко», заголовки-вопросы, таблицы цифр со ссылками,
FAQ под поисковые запросы, раздел «Источники».

Файл индекса генерируется `scripts/news/build_indexes.py`. Правь руками
только если меняешь формат таблицы.

{render_articles_table(rows)}

## Как добавить статью

1. Возьми материал из `data/news/digest/<дата>.md` (флаг new).
2. Следуй промпту `prompts/news/synthesize_world_article.md`.
3. Сохрани файл в эту папку с именем `YYYY-MM-DD-<slug>.md`.
4. Запусти `python scripts/news/build_indexes.py` и `python scripts/news/validate_news.py`.
"""


def build_b2b_index(rows: list[dict]) -> str:
    today = rows[0]["date"] if rows else "нет данных"
    return f"""# Индекс B2B-новостей

**Обновлён:** {today} · **Всего:** {len(rows)}

Короткие новости (300-600 слов) для закупщиков мерча, промо-менеджеров,
HR и декораторов. Формат: суть, факты со ссылками, что сделать, ограничения.

Файл генерируется `scripts/news/build_indexes.py`.

{render_b2b_table(rows)}
"""


def build_digest_index(rows: list[dict]) -> str:
    return f"""# Индекс дайджестов

**Всего:** {len(rows)}

Дайджесты живут в `data/news/digest/` и зеркалятся в `brain/wiki/merch_news/digests/`.
Файл генерируется `scripts/news/build_indexes.py`.

{render_digest_table(rows)}
"""


def build_root_index(articles: list[dict], b2b: list[dict], digests: list[dict]) -> str:
    latest = articles[:5]
    lines = [
        "| Что | Сколько |",
        "|---|---|",
        f"| GEO-статей | {len(articles)} |",
        f"| B2B-новостей | {len(b2b)} |",
        f"| Дайджестов | {len(digests)} |",
        f"| Лент в реестре | {source_count()} |",
    ]
    recent = "\n".join(
        f"- {r['date']} · {r['title']} ({r['source'] or 'без источника'})" for r in latest
    ) or "- пока нет материалов"
    return f"""# Wiki: мировые новости мерча, промо и сувенирки

**Проект:** ЦИФРА18 (типография «Цифра», Ижевск)
**Назначение:** мировой опыт по мерчу, корпоративным подаркам, сувенирке
и промо-маркетингу, переведённый в GEO-статьи и B2B-материалы.

## Структура

```
brain/wiki/merch_news/
├── INDEX.md              # этот файл
├── STATUS.md             # живой статус: что происходит и что дальше
├── sources.md            # реестр лент и их статус
├── automation.md         # расписание, команды, регламент
├── digests/              # дайджесты фетча
├── articles/             # GEO-статьи (структура под цитирование ИИ)
└── b2b/                  # B2B-новости для российской аудитории
```

## Счётчики

{chr(10).join(lines)}

## Последние GEO-статьи

{recent}

## Как это работает

1. `python scripts/news/fetch_news.py --days 3` собирает сырьё
   из лент `scripts/news/sources.json` в `data/news/raw/` и `data/news/digest/`.
2. Агент по промптам `prompts/news/` пишет GEO-статьи и B2B-новости.
3. `python scripts/news/build_indexes.py` пересобирает индексы и зеркалит дайджесты.
4. `python scripts/news/validate_news.py` проверяет качество (гейт).
5. `python scripts/news/fetch_news.py --mark-processed` закрывает материалы.
6. `python scripts/news/health_check.py` проверяет, что прогон отработал.
7. `python scripts/news/health_report.py --days 30` показывает тренд.
8. `python scripts/news/check_sources.py` проверяет живость лент.

Живой статус контура, а не только счётчики: `merch_news/STATUS.md`.
Регламент, команды и таблица правил контракта: `merch_news/automation.md`.

## Связанные документы

- Спека пайплайна: `specs/020-news-pipeline-v2/`
- Исследование автоматизации: `brain/wiki/research/news_automation/`
- Промпты: `prompts/news/`
- Скрипты: `scripts/news/`
"""


def write_if_changed(path: Path, content: str, check_only: bool) -> bool:
    """Возвращает True, если содержимое изменилось (или расходится в check-режиме)."""
    exists = path.exists()
    same = exists and path.read_text(encoding="utf-8") == content
    if same:
        return False
    if check_only:
        return True
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return True


def main() -> int:
    ap = argparse.ArgumentParser(description="Генератор индексов вики новостей")
    ap.add_argument("--check", action="store_true", help="только проверить расхождения")
    ap.add_argument("--json", action="store_true", help="состояние в JSON")
    args = ap.parse_args()

    mirrored = mirror_digests()
    articles = collect(WIKI / "articles")
    b2b = collect(WIKI / "b2b")
    digests = collect_digests()

    broken: list[str] = []
    for folder, rows in (("articles", articles), ("b2b", b2b)):
        for r in rows:
            if not (WIKI / folder / r["file"]).exists():
                broken.append(f"{folder}/{r['file']}")

    targets = [
        (WIKI / "articles" / "INDEX.md", build_articles_index(articles)),
        (WIKI / "b2b" / "INDEX.md", build_b2b_index(b2b)),
        (WIKI / "digests" / "INDEX.md", build_digest_index(digests)),
        (WIKI / "INDEX.md", build_root_index(articles, b2b, digests)),
    ]

    changed: list[str] = []
    for path, content in targets:
        if write_if_changed(path, content, args.check):
            changed.append(str(path.relative_to(ROOT)))

    if args.json:
        print(json.dumps({
            "articles": len(articles),
            "b2b": len(b2b),
            "digests": len(digests),
            "sources": source_count(),
            "stale_indexes": changed,
            "broken": broken,
        }, ensure_ascii=False, indent=2))
        return 1 if broken else 0

    verb = "расходятся с содержимым" if args.check else "пересобраны"
    print(f"GEO-статей: {len(articles)}, B2B: {len(b2b)}, дайджестов: {len(digests)}, лент: {source_count()}")
    if mirrored:
        print(f"Дайджесты отзеркалены в вики ({len(mirrored)}): " + ", ".join(mirrored))
    if changed:
        print(f"Индексы {verb} ({len(changed)}):")
        for c in changed:
            print(f" - {c}")
    else:
        print("Индексы актуальны, изменений нет.")
    if broken:
        print("")
        print(f"БИТЫЕ ССЫЛКИ: {len(broken)}")
        for b in broken:
            print(f" - {b}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())