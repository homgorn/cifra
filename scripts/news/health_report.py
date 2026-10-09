#!/usr/bin/env python3
"""
Тренд прогонов новостного цикла по журналу data/news/health/ (спека 024).

Читает журнал за N дней и печатает: сколько прогонов OK, WARN и FAIL,
сколько проверок падало суммарно и по какой проверке. Разбор без pandas
и без регулярных выражений: журнал машиночитаемый, поля разделены
вертикальной чертой.

Запуск:
    python scripts/news/health_report.py --days 30
"""

import argparse
import sys
from datetime import datetime, timedelta
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = Path(__file__).resolve().parents[2]
HEALTH_DIR = ROOT / "data" / "news" / "health"
KEYS = ("digest", "raw", "validate", "idx", "processed")


def parse_line(line: str) -> dict | None:
    parts = line.strip().split("|")
    if len(parts) < 3:
        return None
    row = {"day": parts[0], "verdict": parts[-1], "fields": {}}
    for part in parts[1:-1]:
        if "=" in part:
            k, val = part.split("=", 1)
            row["fields"][k.strip()] = val.strip()
    return row


def main() -> int:
    ap = argparse.ArgumentParser(description="Тренд прогонов новостного цикла")
    ap.add_argument("--days", type=int, default=30, help="окно в днях")
    args = ap.parse_args()

    if not HEALTH_DIR.exists():
        print(f"Журнала нет: {HEALTH_DIR.relative_to(ROOT)}")
        print("Прогонов ещё не было, тренд считать не по чему.")
        return 0

    cutoff = datetime.now().astimezone() - timedelta(days=args.days)
    rows: list[dict] = []
    for path in sorted(HEALTH_DIR.glob("*.log")):
        try:
            day = datetime.strptime(path.stem, "%Y-%m-%d").replace(tzinfo=cutoff.tzinfo)
        except ValueError:
            continue
        if day < cutoff:
            continue
        for line in path.read_text(encoding="utf-8").splitlines():
            row = parse_line(line)
            if row:
                rows.append(row)

    if not rows:
        print(f"За последние {args.days} дней прогонов не записано.")
        return 0

    verdicts = {"OK": 0, "WARN": 0, "FAIL": 0}
    fails_by_check = {k: 0 for k in KEYS}
    for row in rows:
        verdicts[row["verdict"]] = verdicts.get(row["verdict"], 0) + 1
        for k in KEYS:
            val = row["fields"].get(k, "")
            if val.startswith(("нет", "FAIL", "старее")) or (val and val.startswith("-")):
                fails_by_check[k] += 1

    print(f"Прогонов за {args.days} дней: {len(rows)}")
    print(f"  OK:   {verdicts['OK']}")
    print(f"  WARN: {verdicts['WARN']}")
    print(f"  FAIL: {verdicts['FAIL']}")
    print("")
    print("Падения по проверкам:")
    for k, n in fails_by_check.items():
        mark = "" if n == 0 else "  <- смотреть"
        print(f"  {k:9} {n}{mark}")

    last_fail = [r for r in rows if r["verdict"] == "FAIL"]
    if last_fail:
        print("")
        print(f"Последний FAIL: {last_fail[-1]['day']} -> {last_fail[-1]['fields']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
