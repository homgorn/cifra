#!/usr/bin/env python3
"""
Верификационный прогон новостного цикла (спека 024-news-run-verification).

Пять проверяемых утверждений о прогоне дня:

  1. Дайджест дня существует        data/news/digest/<дата>.md
  2. Сырьё дня обновилось           mtime data/news/raw/<дата>.json сегодня
  3. Валидация зелёная              scripts/news/validate_news.py вернул 0
  4. Индексы не устарели            scripts/news/build_indexes.py --check
  5. Материалы закрыты              processed в state.json вырос

Вердикт: 0-1 упавших проверки это WARN, 2 и больше FAIL. Ноль упавших это OK.

Журнал: одна строка на прогон в data/news/health/<дата>.log, разделитель
вертикальная черта, дописывается. Файл за день один.

Скрипт ничего не удаляет, не пишет в sources.json и не чинит ленты:
починка падающей ленты это решение человека.

Запуск:
    python scripts/news/health_check.py
"""

import json
import subprocess
import sys
from datetime import datetime
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = Path(__file__).resolve().parents[2]
NEWS = ROOT / "scripts" / "news"
DIGEST_DIR = ROOT / "data" / "news" / "digest"
RAW_DIR = ROOT / "data" / "news" / "raw"
HEALTH_DIR = ROOT / "data" / "news" / "health"
STATE_FILE = ROOT / "data" / "news" / "state.json"


def local_date() -> str:
    """Дата прогона.

    Считается так же, как в fetch_news.py: локальная зона машины, а не UTC.
    Иначе на машине в другом часовом поясе скрипт искал бы файл дайджеста,
    которого нет, и писал бы WARN каждый прогон.
    """
    return datetime.now().astimezone().strftime("%Y-%m-%d")


def run_script(name: str, *args: str) -> tuple[int, str]:
    proc = subprocess.run(
        [sys.executable, str(NEWS / name), *args],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    return proc.returncode, (proc.stdout or "") + (proc.stderr or "")


def processed_count() -> int:
    try:
        state = json.loads(STATE_FILE.read_text(encoding="utf-8"))
    except Exception:
        return 0
    return len(state.get("processed", {}))


def last_log_line(day: str) -> str | None:
    path = HEALTH_DIR / f"{day}.log"
    if not path.exists():
        return None
    lines = [l for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]
    return lines[-1] if lines else None


def parse_prev_processed(line: str | None) -> int | None:
    if not line:
        return None
    for part in line.split("|"):
        if part.startswith("processed="):
            raw = part.split("=", 1)[1].strip()
            try:
                return int(raw.lstrip("+"))
            except ValueError:
                return None
    return None


def check_digest(day: str) -> tuple[bool, str]:
    path = DIGEST_DIR / f"{day}.md"
    ok = path.exists()
    return ok, "да" if ok else "нет"


def check_raw(day: str) -> tuple[bool, str]:
    path = RAW_DIR / f"{day}.json"
    if not path.exists():
        return False, "нет"
    age = datetime.now().timestamp() - path.stat().st_mtime
    fresh = age < 20 * 3600
    if fresh:
        return True, "да"
    return False, f"старее{int(age // 3600)}ч"


def check_validate() -> tuple[bool, str]:
    code, out = run_script("validate_news.py")
    if code == 0:
        return True, "PASSED"
    fails = [l for l in out.splitlines() if l.startswith(" - ")]
    return False, f"FAIL({len(fails)})"


def check_indexes() -> tuple[bool, str]:
    code, out = run_script("build_indexes.py", "--check")
    if code == 0 and "актуальны" in out:
        return True, "да"
    stale = [l for l in out.splitlines() if l.strip().startswith("- ")]
    return False, f"нет({len(stale)})"


def check_processed(previous: int | None) -> tuple[bool, str]:
    current = processed_count()
    if previous is None:
        return True, "база"
    delta = current - previous
    return delta > 0, f"{delta:+d}"


def main() -> int:
    day = local_date()
    prev = parse_prev_processed(last_log_line(day))

    checks = [
        ("Дайджест дня создан", *check_digest(day)),
        ("Сырьё дня обновилось", *check_raw(day)),
        ("Валидация зелёная", *check_validate()),
        ("Индексы актуальны", *check_indexes()),
        ("Материалы закрыты", *check_processed(prev)),
    ]
    keys = ("digest", "raw", "validate", "idx", "processed")

    for (name, ok, val), key in zip(checks, keys):
        print(f"[{'PASS' if ok else 'FAIL'}] {name}: {val}")

    failed = sum(1 for _, ok, _ in checks if not ok)
    verdict = "OK" if failed == 0 else ("FAIL" if failed >= 2 else "WARN")

    print("")
    print(f"Упало проверок: {failed} из 5. Вердикт: {verdict}")

    HEALTH_DIR.mkdir(parents=True, exist_ok=True)
    log = HEALTH_DIR / f"{day}.log"
    line = "|".join(
        [day] + [f"{key}={val}" for key, (_, _, val) in zip(keys, checks)] + [verdict]
    )
    with log.open("a", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(f"Журнал: {log.relative_to(ROOT)}")

    return 1 if verdict == "FAIL" else 0


if __name__ == "__main__":
    sys.exit(main())
