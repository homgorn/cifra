#!/usr/bin/env python3
"""
Поиск дублей сюжетов в вики новостей: brain/wiki/merch_news/.

Зачем. Дедуп сюжетов между лентами существует пока только в прозе промпта:
решение принимает модель в контексте, и оно не воспроизводится между прогонами.
За прогон 2026-10-09 это дало три пары дублей по одному сюжету, которые
поймал только разбор вручную. Этот скрипт ловит тот же класс ошибок без модели.

Что делает:
  - строит отпечаток для каждого файла: заголовок, первые слова первых абзацев
    и при наличии source_url, сам URL;
  - сравнивает пары внутри папки и между папками (статья против статьи,
    статья против новости, новость против новости);
  - выводит пары с коэффициентом похожести выше порога.

Метод. Без scikit-learn: в проекте нет sklearn, и ставить зависимость ради
скрипта, который запускается каждый прогон, неразумно. Используется
стандартная библиотека: shingles из слов заголовка, взвешенный Jaccard плюс
Dice на 3-граммах символов заголовка, точное совпадение URL как усиление.

Почему не embeddings. Русскоязычные модели требуют весов на сотни мегабайт и
GPU для вменяемого качества. Для дедупа заголовков новостей это не нужно:
совпадение сюжета почти всегда видно в заголовке и в URL.

Запуск:
    python scripts/news/find_duplicates.py
    python scripts/news/find_duplicates.py --threshold 0.55
    python scripts/news/find_duplicates.py --json

Код возврата: 0 если дублей не найдено, 1 если найдены, 2 если папки нет.
Ненулевой код не считается падением прогона: это сигнал редактору.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from itertools import combinations
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = Path(__file__).resolve().parents[2]
WIKI = ROOT / "brain" / "wiki" / "merch_news"

FM_RE = re.compile(r"^---\s*\n(.*?)\n---", re.S)
WORD_RE = re.compile(r"[a-zа-яё0-9]+")
H1_RE = re.compile(r"^#\s+(.+)$", re.M)

STOP = {
    "и", "в", "на", "с", "по", "для", "от", "к", "а", "но", "как", "что",
    "это", "из", "за", "до", "не", "то", "же", "мы", "вы", "их", "он",
    "the", "a", "an", "of", "to", "for", "and", "or", "in", "on", "is",
    "how", "why", "what", "when", "with", "your", "you", "it",
}


def frontmatter(text: str) -> dict[str, str]:
    m = FM_RE.match(text)
    if not m:
        return {}
    out: dict[str, str] = {}
    for line in m.group(1).splitlines():
        kv = re.match(r"^([A-Za-z_]+):\s*(.*)$", line.strip())
        if kv:
            out[kv.group(1)] = kv.group(2).strip().strip('"').strip("'")
    return out


def norm_url(url: str) -> str:
    """Хост + путь без схемы, query и трейлинга слэша."""
    url = url.strip().rstrip("/")
    if not url:
        return ""
    url = re.sub(r"^https?://", "", url)
    url = url.split("?", 1)[0]
    url = re.sub(r"^www\.", "", url)
    return url.lower()


def tokens(text: str) -> list[str]:
    return [w for w in WORD_RE.findall(text.lower()) if w not in STOP and len(w) > 2]


def shingles(words: list[str], n: int = 2) -> set[tuple[str, ...]]:
    if len(words) < n:
        return {tuple(words)} if words else set()
    return {tuple(words[i:i + n]) for i in range(len(words) - n + 1)}


def char_trigrams(text: str) -> set[str]:
    t = re.sub(r"\s+", " ", text.lower().strip())
    if len(t) < 3:
        return {t} if t else set()
    return {t[i:i + 3] for i in range(len(t) - 2)}


def jaccard(a: set, b: set) -> float:
    if not a or not b:
        return 0.0
    inter = len(a & b)
    return inter / (len(a) + len(b) - inter)


def dice(a: set, b: set) -> float:
    if not a or not b:
        return 0.0
    return 2 * len(a & b) / (len(a) + len(b))


def fingerprint(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    fm = frontmatter(text)
    h1 = H1_RE.search(text)
    title = fm.get("title") or (h1.group(1) if h1 else path.stem)
    lead = text.split("---", 2)[-1]
    lead_words = [w for w in WORD_RE.findall(lead.lower()) if w not in STOP and len(w) > 2]
    url = norm_url(fm.get("source_url", ""))
    return {
        "path": path,
        "name": path.name,
        "folder": path.parent.name,
        "date": fm.get("date", ""),
        "title": title,
        "url": url,
        "title_shingles": shingles(tokens(title)),
        "title_trigrams": char_trigrams(title),
        "lead_shingles": shingles(lead_words[:40]),
    }


def similarity(a: dict, b: dict) -> tuple[float, list[str], str]:
    """Возвращает коэффициент 0-1, признаки и вердикт.

    Вердикт duplicate: два файла одного типа по одному источнику.
    Вердикт shared_source: файл GEO-статьи и файл B2B-новости по одному
    источнику. Это норма проекта, шаг 4 промпта строит B2B-новость из
    материала, по которому уже написан GEO-текст. Такой случай не дубль.
    Вердикт similar: разные источники, похожий заголовок.
    """
    reasons: list[str] = []

    if a["url"] and a["url"] == b["url"]:
        if a["folder"] == b["folder"]:
            return 1.0, ["совпадает source_url, оба файла одного типа"], "duplicate"
        return 1.0, ["совпадает source_url, статья и B2B-новость"], "shared_source"

    t_sim = dice(a["title_trigrams"], b["title_trigrams"])
    s_sim = jaccard(a["title_shingles"], b["title_shingles"]) if (
        a["title_shingles"] and b["title_shingles"]) else 0.0
    lead_sim = jaccard(a["lead_shingles"], b["lead_shingles"]) if (
        a["lead_shingles"] and b["lead_shingles"]) else 0.0

    score = 0.45 * t_sim + 0.35 * s_sim + 0.20 * lead_sim
    if t_sim >= 0.5:
        reasons.append(f"заголовки схожи {t_sim:.2f}")
    if s_sim >= 0.4:
        reasons.append(f"пересечение слов {s_sim:.2f}")
    if lead_sim >= 0.3:
        reasons.append(f"похожие лиды {lead_sim:.2f}")
    return score, reasons, "similar"


def collect() -> list[dict]:
    items: list[dict] = []
    for folder in ("articles", "b2b", "digests"):
        d = WIKI / folder
        if not d.exists():
            continue
        for p in sorted(d.glob("*.md")):
            if p.name == "INDEX.md":
                continue
            items.append(fingerprint(p))
    return items


def already_marked(items: list[dict]) -> set[tuple[str, str]]:
    """Пары, где дубль уже помечен вручную: их повторно не ругаем."""
    marked: set[tuple[str, str]] = set()
    for it in items:
        text = it["path"].read_text(encoding="utf-8")
        m = re.search(r"^duplicate_of:\s*\"?([^\"\n]+)\"?", text, re.M)
        if m:
            target = Path(m.group(1).strip()).name
            marked.add(tuple(sorted((it["name"], target))))
    return marked


def main() -> int:
    ap = argparse.ArgumentParser(description="Поиск дублей сюжетов в вики новостей")
    ap.add_argument("--threshold", type=float, default=0.45,
                    help="порог коэффициента похожести, по умолчанию 0.45")
    ap.add_argument("--json", action="store_true", help="вывод в JSON")
    args = ap.parse_args()

    if not WIKI.exists():
        print(f"Нет папки {WIKI}")
        return 2

    items = collect()
    if not items:
        print("Нет файлов для сравнения")
        return 0

    marked = already_marked(items)
    found: list[dict] = []
    for a, b in combinations(items, 2):
        key = tuple(sorted((a["name"], b["name"])))
        score, reasons, verdict = similarity(a, b)
        if verdict == "shared_source":
            continue
        if score >= args.threshold and reasons:
            found.append({
                "score": round(score, 3),
                "verdict": verdict,
                "a": str(a["path"].relative_to(ROOT)),
                "b": str(b["path"].relative_to(ROOT)),
                "title_a": a["title"],
                "title_b": b["title"],
                "reasons": reasons,
                "already_marked": key in marked,
            })

    found.sort(key=lambda d: -d["score"])

    if args.json:
        print(json.dumps({
            "threshold": args.threshold,
            "files_scanned": len(items),
            "pairs_found": len(found),
            "pairs": found,
        }, ensure_ascii=False, indent=2))
        return 1 if found else 0

    print(f"Файлов: {len(items)}, порог: {args.threshold}")
    print("Пары «статья + B2B по одному источнику» исключены: это норма слоя")
    if not found:
        print("Дублей не найдено")
        return 0

    unmarked = [d for d in found if not d["already_marked"]]
    real_dupes = [d for d in found if d["verdict"] == "duplicate"]
    print(f"Пар выше порога: {len(found)}, из них не помечены: {len(unmarked)}")
    print(f"Точных дублей (один тип, один источник): {len(real_dupes)}")
    print("")
    for d in found:
        flag = "помечен" if d["already_marked"] else "НЕ ПОМЕЧЕН"
        print(f"[{d['score']:.2f}] {d['verdict']} | {flag}")
        print(f"   A: {d['a']}")
        print(f"      {d['title_a'][:100]}")
        print(f"   B: {d['b']}")
        print(f"      {d['title_b'][:100]}")
        print(f"   почему: {', '.join(d['reasons'])}")
        print("")
    print("Что делать с непомеченными парами: выбери канон по метрикам гейта")
    print("(R8 длина, R5 плотность чисел со ссылкой, R3 наличие таблицы).")
    print("Проигравший файл не удаляется: status: duplicate + duplicate_of.")
    return 1


if __name__ == "__main__":
    sys.exit(main())