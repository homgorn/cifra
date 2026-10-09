#!/usr/bin/env python3
"""
Валидатор вики новостей: brain/wiki/merch_news/.

Структурные правила (действуют на все файлы):
  1. frontmatter есть и обязательные поля заполнены (title, date, type, status)
  2. нет em-dash и en-dash во всех файлах вики
  3. нет заглушек TODO/TBD/заполнить
  4. у статей типа geo-article есть блок источников и хотя бы одна ссылка
  5. минимальная длина: статья 4000 символов, B2B 1200 символов
  6. дата в имени файла совпадает с полем date во frontmatter
  7. индексы (INDEX.md) ссылаются на существующие файлы

Правила контракта (введены по спека 025-news-contract-hard-gates,
применяются к файлам с date >= GATES_FROM, старые файлы не трогаются):

  FAIL  R2  ответ-first абзац 40-80 слов
  FAIL  R6  минимум 3 вопроса в FAQ
  FAIL  R10 блок действий для типографии или её B2B-клиента
  FAIL  R11 минимум 2 числа, у которых в абзаце есть ссылка на источник
  FAIL  R14 стоп-лист штампов
  FAIL  C1  поле confidence заполнено и не ниже 8
  FAIL  C2  поле source_name заполнено

  WARN  R3  есть таблица или маркированный список
  WARN  R4  есть внутренняя ссылка на соседний материал
  WARN  R5  плотность чисел со ссылкой: не реже одной на 200 слов
  WARN  R8  длина в заявленном диапазоне (800-1500 GEO, 300-600 B2B)

Код возврата зависит только от FAIL. WARN печатается и попадает в отчёт.

Запуск:
    python scripts/news/validate_news.py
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

# Порог вступления правил контракта. Правило введено задним числом,
# старые материалы ему не соответствуют, и это не повод их переписывать.
GATES_FROM = "2026-10-09"

# R14. Список короткий и расширяемый по факту находок: длинный стоп-лист
# превращает гейт в запрет на любые обороты.
CLICHES = [
    "в современном мире",
    "данная тенденция",
    "в наше время",
    "нельзя не отметить",
    "является неоспоримым",
    "стоит отметить, что",
]

MIN_CONFIDENCE = 8
R2_MIN, R2_MAX = 40, 80
R6_MIN_QUESTIONS = 3
R11_MIN_LINKED_NUMBERS = 2
R5_NUMBERS_PER_WORD = 1 / 200

GEO_WORD_RANGE = (800, 1500)
B2B_WORD_RANGE = (300, 600)

# Блоки с действиями. Принимаются все формулировки, которые используются
# в вики: жёсткий список заголовков ломал бы материалы без смысла.
ACTION_HEADINGS = (
    "практика для типографии",
    "что с этим делать",
    "что сделать",
)
DIGEST_HEADING = "что случилось"
FAQ_HEADING = "faq"
SOURCES_HEADING = "источники"

MD_LINK = re.compile(r"\[[^\]]*\]\([^)]+\)")
HTTP_LINK = re.compile(r"\[[^\]]*\]\(https?://[^)]+\)")
HAS_DIGIT = re.compile(r"\d")
INTERNAL_LINK = re.compile(r"\[[^\]]*\]\((?!https?:)[^)]+\.md\)")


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


def sections(text: str) -> dict[str, str]:
    """Режет markdown на секции по H2. Ключ - заголовок в нижнем регистре."""
    out: dict[str, list[str]] = {}
    current = "_preamble"
    buf: list[str] = []
    for line in text.splitlines():
        if line.startswith("## "):
            out[current] = buf
            current = line[3:].strip().lower()
            buf = []
        else:
            buf.append(line)
    out[current] = buf
    return {k: "\n".join(v) for k, v in out.items()}


def find_section(sec: dict[str, str], needle: str) -> str | None:
    for key, body in sec.items():
        if needle in key:
            return body
    return None


def paragraphs(text: str) -> list[str]:
    """Абзацы без заголовков, таблиц и списков."""
    out: list[str] = []
    for block in re.split(r"\n\s*\n", text):
        block = block.strip()
        if not block:
            continue
        if block.startswith(("#", "|", "-", "*", ">", "1.")):
            continue
        out.append(block)
    return out


def first_prose_paragraph(text: str) -> str:
    paras = paragraphs(text)
    return paras[0] if paras else ""


def word_count(text: str) -> int:
    return len(text.split())


def linked_number_paragraphs(text: str) -> int:
    """Сколько абзацев содержат и число, и ссылку на внешний источник."""
    count = 0
    for p in paragraphs(text):
        if HAS_DIGIT.search(p) and HTTP_LINK.search(p):
            count += 1
    return count


def check_confidence(path: Path, fm: dict, errors: list[str]) -> None:
    raw = (fm.get("confidence") or "").strip()
    if not raw:
        errors.append(f"{path.relative_to(ROOT)}: нет поля confidence (C1)")
        return
    m = re.match(r"^(\d+)", raw)
    if not m:
        errors.append(f"{path.relative_to(ROOT)}: confidence '{raw}' не число (C1)")
        return
    if int(m.group(1)) < MIN_CONFIDENCE:
        errors.append(
            f"{path.relative_to(ROOT)}: confidence {m.group(1)} ниже {MIN_CONFIDENCE} (C1)"
        )


def check_source_name(path: Path, fm: dict, errors: list[str]) -> None:
    if not (fm.get("source_name") or "").strip():
        errors.append(f"{path.relative_to(ROOT)}: нет поля source_name (C2)")


def check_answer_first(path: Path, sec: dict[str, str], text: str, errors: list[str]) -> None:
    """R2: ответ-first абзац под первым содержательным H2."""
    body = find_section(sec, DIGEST_HEADING)
    if body is None:
        for key in sec:
            if key != "_preamble" and not key.startswith(FAQ_HEADING) \
                    and not key.startswith(SOURCES_HEADING):
                body = sec[key]
                break
    if not body:
        errors.append(f"{path.relative_to(ROOT)}: нет ни одного содержательного H2 (R2)")
        return
    para = first_prose_paragraph(body)
    words = word_count(para)
    if words < R2_MIN:
        errors.append(f"{path.relative_to(ROOT)}: ответ-first абзац {words} слов < {R2_MIN} (R2)")
    elif words > R2_MAX:
        errors.append(f"{path.relative_to(ROOT)}: ответ-first абзац {words} слов > {R2_MAX} (R2)")

    title = text.splitlines()
    h1 = next((l[2:].strip() for l in title if l.startswith("# ")), "")
    if h1.rstrip().endswith("?"):
        first_word = para.split()[0] if para.split() else ""
        if first_word not in ("Да.", "Нет.", "Да", "Нет"):
            errors.append(
                f"{path.relative_to(ROOT)}: вопросительный заголовок, а ответ начинается "
                f"с '{first_word}' вместо 'Да.' или 'Нет.' (R2)"
            )


def check_faq_count(path: Path, sec: dict[str, str], errors: list[str]) -> None:
    body = find_section(sec, FAQ_HEADING)
    if body is None:
        errors.append(f"{path.relative_to(ROOT)}: нет секции FAQ (R6)")
        return
    questions = len(re.findall(r"^###\s+\S", body, re.M))
    if questions < R6_MIN_QUESTIONS:
        errors.append(
            f"{path.relative_to(ROOT)}: в FAQ {questions} вопросов < {R6_MIN_QUESTIONS} (R6)"
        )


def check_action_block(path: Path, sec: dict[str, str], errors: list[str]) -> None:
    for key in sec:
        if any(h in key for h in ACTION_HEADINGS):
            return
    errors.append(
        f"{path.relative_to(ROOT)}: нет блока действий для типографии или её B2B-клиента (R10)"
    )


def check_linked_numbers(path: Path, sec: dict[str, str], text: str,
                         errors: list[str], warns: list[str]) -> None:
    """R11 (FAIL) и R5 (WARN). Числа считаются по всему телу, FAQ и таблицы."""
    body_parts = [
        b for key, b in sec.items()
        if not key.startswith(SOURCES_HEADING)
    ]
    body = "\n".join(body_parts)
    linked = linked_number_paragraphs(body) + len(
        [row for row in body.splitlines()
         if row.strip().startswith("|") and HAS_DIGIT.search(row) and HTTP_LINK.search(row)]
    )
    if linked < R11_MIN_LINKED_NUMBERS:
        errors.append(
            f"{path.relative_to(ROOT)}: чисел со ссылкой на источник {linked} "
            f"< {R11_MIN_LINKED_NUMBERS} (R11)"
        )
    words = word_count(text)
    if words and linked / words < R5_NUMBERS_PER_WORD:
        warns.append(
            f"{path.relative_to(ROOT)}: плотность чисел со ссылкой {linked / words:.3f} "
            f"ниже нормы 0.005 (R5)"
        )


def check_cliches(path: Path, text: str, errors: list[str]) -> None:
    low = text.lower()
    for cl in CLICHES:
        if cl in low:
            line = next(
                (i + 1 for i, l in enumerate(text.splitlines()) if cl in l.lower()), "?"
            )
            errors.append(f"{path.relative_to(ROOT)}: штамп '{cl}' (строка {line}) (R14)")


def check_soft_rules(path: Path, text: str, kind: str, warns: list[str]) -> None:
    if not ("|" in text or re.search(r"^[-*]\s+\S", text, re.M)):
        warns.append(f"{path.relative_to(ROOT)}: нет ни таблицы, ни маркированного списка (R3)")
    if not INTERNAL_LINK.search(text):
        warns.append(f"{path.relative_to(ROOT)}: нет внутренней ссылки на соседний материал (R4)")
    rng = GEO_WORD_RANGE if kind == "geo" else B2B_WORD_RANGE
    words = word_count(text)
    if not (rng[0] <= words <= rng[1]):
        warns.append(
            f"{path.relative_to(ROOT)}: длина {words} слов вне диапазона "
            f"{rng[0]}-{rng[1]} (R8)"
        )


def check_article(path: Path, kind: str, errors: list[str], warns: list[str]) -> None:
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

    if fm.get("date", "") >= GATES_FROM:
        sec = sections(text)
        check_confidence(path, fm, errors)
        check_source_name(path, fm, errors)
        check_answer_first(path, sec, text, errors)
        check_cliches(path, text, errors)
        if kind == "geo":
            check_faq_count(path, sec, errors)
        check_action_block(path, sec, errors)
        check_linked_numbers(path, sec, text, errors, warns)
        check_soft_rules(path, text, kind, warns)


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
    warns: list[str] = []
    if not WIKI.exists():
        print(f"Нет папки {WIKI}, нечего проверять")
        return 1

    articles = sorted((WIKI / "articles").glob("*.md")) if (WIKI / "articles").exists() else []
    b2b = sorted((WIKI / "b2b").glob("*.md")) if (WIKI / "b2b").exists() else []
    digests = sorted((WIKI / "digests").glob("*.md")) if (WIKI / "digests").exists() else []

    articles = [p for p in articles if p.name != "INDEX.md"]
    b2b = [p for p in b2b if p.name != "INDEX.md"]
    digests = [p for p in digests if p.name != "INDEX.md"]

    gated = sum(
        1 for p in articles + b2b
        if (parse_frontmatter(p.read_text(encoding="utf-8")).get("date") or "") >= GATES_FROM
    )

    for p in articles:
        check_article(p, "geo", errors, warns)
    for p in b2b:
        check_article(p, "b2b", errors, warns)
    for p in digests:
        check_text(p, errors)

    for idx in [WIKI / "INDEX.md", WIKI / "articles" / "INDEX.md",
                WIKI / "b2b" / "INDEX.md", WIKI / "digests" / "INDEX.md"]:
        check_index_links(idx, errors)

    print(f"Статей: {len(articles)}, B2B: {len(b2b)}, дайджестов: {len(digests)}")
    print(f"Правила контракта (date >= {GATES_FROM}): под ними {gated} файлов")

    if warns:
        print("")
        print(f"WARN: {len(warns)}")
        for w in warns:
            print(f" ~ {w}")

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
