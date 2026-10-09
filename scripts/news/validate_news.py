#!/usr/bin/env python3
"""
Валидатор вики новостей: brain/wiki/merch_news/.

Проверяет статьи и B2B-новости:
 1. frontmatter есть и обязательные поля заполнены (title, date, type, status)
 2. нет em-dash и en-dash во всех файлах вики
 3. нет заглушек TODO/TBD/заполнить
 4. у статей типа geo-article есть блок источников и хотя бы одна ссылка
 5. минимальная длина: статья 4000 символов, B2B 1200 символов
 6. дата в имени файла совпадает с полем date во frontmatter
 7. индексы (INDEX.md) ссылаются на существующие файлы

Возврат: 0 зелёно, 1 есть ошибки. Список ошибок печатается.

Запуск: python scripts/news/validate_news.py
"""

import re
import sys
from datetime import datetime
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = Path(__file__).resolve().parents[2]
WIKI = ROOT / "brain" / "wiki" / "merch_news"

BANNED_DASHES = ["\u2014", "\u2013"]  # em-dash, en-dash
PLACEHOLDERS = ["TODO", "TBD", "FIXME", "заполнить позже", "ЗАПОЛНИТЬ"]
MIN_GEO = 4000
MIN_B2B = 1200


def check_text(path: Path, errors: list[str]) -> str:
    text = path.read_text(encoding="utf-8")
    for dash in BANNED_DASHES:
        if dash in text:
            line = next((i + 1 for i, l in enumerate(text.splitlines()) if dash in l), "?")
            errors.append(f"{path.relative_to(ROOT)}: запрещённый тире (строка {line})")
    for ph in PLACEHOLDERS:
        if ph in text:
            errors.append(f"{path.relative_to(ROOT)}: заглушка '{ph}'")
    return text


def parse_frontmatter(text: str) -> dict:
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end == -1:
        return {}
    fm: dict = {}
    for line in text[3:end].splitlines():
        m = re.match(r"^(\w+):\s*(.*)$", line.strip())
        if m:
            fm[m.group(1)] = m.group(2).strip().strip('"').strip("'")
    return fm


def check_article(path: Path, kind: str, errors: list[str]) -> None:
    text = check_text(path, errors)
    fm = parse_frontmatter(text)
    if not fm:
        errors.append(f"{path.relative_to(ROOT)}: нет frontmatter")
        return
    for field in ("title", "date", "type", "status"):
        if not fm.get(field):
            errors.append(f"{path.relative_to(ROOT)}: пустое поле frontmatter '{field}'")
    m = re.match(r"^(\d{4}-\d{2}-\d{2})", path.stem)
    if m and fm.get("date") and m.group(1) != fm["date"]:
        errors.append(
            f"{path.relative_to(ROOT)}: дата файла {m.group(1)} не совпадает с date {fm['date']}"
        )
    if not re.search(r"https?://", text):
        errors.append(f"{path.relative_to(ROOT)}: ни одной ссылки на источник")
    if kind == "geo":
        if "## Источники" not in text:
            errors.append(f"{path.relative_to(ROOT)}: нет секции '## Источники'")
        if len(text) < MIN_GEO:
            errors.append(
                f"{path.relative_to(ROOT)}: длина {len(text)} < {MIN_GEO} для GEO-статьи"
            )
        if "## FAQ" not in text:
            errors.append(f"{path.relative_to(ROOT)}: нет секции '## FAQ'")
        # GEO-контракт v2 (с 2026-10-08): блок «Коротко» с самодостаточными
        # тезисами. Статьи старше даты вступления v2 не проверяем.
        if fm.get("date", "") >= "2026-10-08" and "## Коротко" not in text:
            errors.append(
                f"{path.relative_to(ROOT)}: нет секции '## Коротко' (GEO-контракт v2)"
            )
    if kind == "b2b" and len(text) < MIN_B2B:
        errors.append(
            f"{path.relative_to(ROOT)}: длина {len(text)} < {MIN_B2B} для B2B-новости"
        )


def check_index_links(index_path: Path, errors: list[str]) -> None:
    if not index_path.exists():
        return
    text = check_text(index_path, errors)
    for m in re.finditer(r"\]\((?!http)([^)]+\.md)\)", text):
        target = (index_path.parent / m.group(1)).resolve()
        if not target.exists():
            errors.append(
                f"{index_path.relative_to(ROOT)}: битая ссылка на {m.group(1)}"
            )


def main() -> int:
    errors: list[str] = []
    if not WIKI.exists():
        print(f"Нет папки {WIKI}, нечего проверять")
        return 1

    articles = sorted((WIKI / "articles").glob("*.md")) if (WIKI / "articles").exists() else []
    b2b = sorted((WIKI / "b2b").glob("*.md")) if (WIKI / "b2b").exists() else []
    digests = sorted((WIKI / "digests").glob("*.md")) if (WIKI / "digests").exists() else []

    articles = [p for p in articles if p.name != "INDEX.md"]
    b2b = [p for p in b2b if p.name != "INDEX.md"]
    digests = [p for p in digests if p.name != "INDEX.md"]

    for p in articles:
        check_article(p, "geo", errors)
    for p in b2b:
        check_article(p, "b2b", errors)
    for p in digests:
        check_text(p, errors)

    for idx in [WIKI / "INDEX.md", WIKI / "articles" / "INDEX.md",
                WIKI / "b2b" / "INDEX.md", WIKI / "digests" / "INDEX.md"]:
        check_index_links(idx, errors)

    print(f"Статей: {len(articles)}, B2B: {len(b2b)}, дайджестов: {len(digests)}")
    if errors:
        print("")
        print(f"ОШИБОК: {len(errors)}")
        for e in errors:
            print(f" - {e}")
        return 1
    print("PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
