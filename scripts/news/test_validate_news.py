#!/usr/bin/env python3
"""
Тест-кейсы правил контракта валидатора (спека 025, критерии 1 и 4).

Правила проверяются на синтетических текстах: положительный пример должен
проходить, отрицательный должен падать с ожидаемым кодом. Тест не трогает
вики и не пишет в неё ничего.

Запуск:
    python scripts/news/test_validate_news.py
"""

import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "news"))

import validate_news as v  # noqa: E402

# Хелпер: путь не нужен реальный, валидатор печатает только relative_to(ROOT),
# поэтому используем существующий файл как имя-носитель.
NAME = ROOT / "brain" / "wiki" / "merch_news" / "articles" / "TEST.md"

BASE_FM = """---
title: "Тестовый материал"
date: "2026-10-09"
type: geo-article
source_url: "https://example.com/a"
source_name: "Test Source"
status: draft
confidence: 8/10
---
"""

LEAD_OK = (
    "Да, типографии берут плату за подготовку файлов к печати. В 330 выпуске "
    "подкаста владельцы мастерской из Миссури разобрали поток таких заказов: "
    "клиенты присылают растровые картинки низкого разрешения и считают их "
    "готовыми векторами, на подгонку уходят часы, и это ломает план цеха, "
    "а тираж встаёт."
)

BODY_OK = """## Что случилось

{lead}

## Коротко

- **Первый тезис с числом: 24 проекта** ([источник](https://example.com/b)).
- **Второй тезис со ссылкой: 5 брендов** ([источник](https://example.com/c)).

## Практика для типографии

1. Сделать первое действие.
2. Сделать второе действие.

## FAQ

### Первый вопрос?
Ответ.

### Второй вопрос?
Ответ.

### Третий вопрос?
Ответ.

## Источники

1. [Материал](https://example.com/a), 2026-10-09.
"""


def build(lead: str = LEAD_OK, fm: str = BASE_FM, body: str = BODY_OK,
          h1: str = "") -> str:
    head = f"\n{h1}\n\n" if h1 else ""
    return fm + "\n" + head + body.format(lead=lead)


def run(text: str, kind: str = "geo") -> list[str]:
    errors: list[str] = []
    warns: list[str] = []
    v.check_confidence(NAME, v.parse_frontmatter(text), errors)
    v.check_source_name(NAME, v.parse_frontmatter(text), errors)
    sec = v.sections(text)
    v.check_answer_first(NAME, sec, text, errors)
    v.check_cliches(NAME, text, errors)
    if kind == "geo":
        v.check_faq_count(NAME, sec, errors)
    v.check_action_block(NAME, sec, errors)
    v.check_linked_numbers(NAME, sec, text, errors, warns)
    return errors


def case(title: str, expect_fail: bool, errors: list[str], code: str) -> bool:
    hit = [e for e in errors if code in e]
    ok = bool(hit) == expect_fail
    mark = "OK  " if ok else "СБОЙ"
    print(f"[{mark}] {title}: {'ожидаемый код найден: ' + hit[0] if hit else 'ошибок нет'}")
    return ok


def main() -> int:
    results: list[bool] = []

    results.append(case("эталон проходит", False, run(build()), "R2"))
    results.append(case(
        "лид короче 40 слов", True,
        run(build(lead="Да, так бывает в печати.")), "R2",
    ))
    results.append(case(
        "лид длиннее 80 слов", True,
        run(build(lead="Да. " + "слово " * 90)), "R2",
    ))
    results.append(case(
        "вопрос в H1 и ответ без Да./Нет.", True,
        run(build(h1="# Правильно ли платить за препресс?")), "R2",
    ))
    results.append(case(
        "вопрос в H1 и ответ Да.", False,
        run(build(lead="Да. Типографии берут плату за подготовку файлов к печати. "
                       "В 330 выпуске подкаста владельцы мастерской из Миссури "
                       "разобрали поток таких заказов: клиенты присылают растровые "
                       "картинки низкого разрешения и считают их готовыми векторами, "
                       "на подгонку уходят часы, и план цеха ломается.",
                  h1="# Правильно ли платить за препресс?")), "R2",
    ))
    results.append(case(
        "FAQ из двух вопросов", True,
        run(build().replace("### Третий вопрос?\nОтвет.\n", "")), "R6",
    ))
    results.append(case(
        "нет блока действий", True,
        run(build().replace(
            "## Практика для типографии\n\n1. Сделать первое действие.\n"
            "2. Сделать второе действие.\n\n", ""
        )), "R10",
    ))
    results.append(case(
        "одно число со ссылкой вместо двух", True,
        run(build().replace(
            "- **Второй тезис со ссылкой: 5 брендов** "
            "([источник](https://example.com/c)).\n", ""
        )), "R11",
    ))
    results.append(case(
        "штамп в тексте", True,
        run(build().replace(
            "## Коротко", "В современном мире это важно.\n\n## Коротко"
        )), "R14",
    ))
    results.append(case(
        "нет confidence", True,
        run(build(fm=BASE_FM.replace("confidence: 8/10\n", ""))), "C1",
    ))
    results.append(case(
        "confidence ниже 8", True,
        run(build(fm=BASE_FM.replace("confidence: 8/10", "confidence: 6/10"))), "C1",
    ))
    results.append(case(
        "нет source_name", True,
        run(build(fm=BASE_FM.replace("source_name: \"Test Source\"\n", ""))), "C2",
    ))
    results.append(case(
        "B2B без FAQ не падает по R6", False,
        run(build().replace(
            "## FAQ\n\n### Первый вопрос?\nОтвет.\n\n### Второй вопрос?\nОтвет.\n\n"
            "### Третий вопрос?\nОтвет.\n\n", ""
        ), kind="b2b"), "R6",
    ))

    print("")
    print(f"Кейсов: {len(results)}, прошло: {sum(results)}, провалено: {len(results) - sum(results)}")
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
