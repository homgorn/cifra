#!/usr/bin/env python3
"""
Health-check лент из scripts/news/sources.json.

Проверяет каждую ленту фактическим HTTP-запросом и печатает вердикт:
живая / мёртвая / антибот / не-XML / сетевая ошибка.

Код возврата всегда 0: это диагностика, а не гейт. Гейт пайплайна
остаётся за fetch_news.py и validate_news.py.

Запуск:
    python scripts/news/check_sources.py                 # все ленты
    python scripts/news/check_sources.py --json          # машинный вывод
    python scripts/news/check_sources.py --only ppai,sostav
    python scripts/news/check_sources.py --slow          # timeout 45s вместо 20s
"""

import argparse
import json
import re
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = Path(__file__).resolve().parents[2]
SOURCES_FILE = ROOT / "scripts" / "news" / "sources.json"

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/126.0 Safari/537.36 Cifra18NewsBot/1.0"
)

# Признаки, по которым HTML-страницу отличаем от ленты.
ITEM_RE = re.compile(r"<(item|entry)[\s>]", re.I)
RSS_LINK_RE = re.compile(
    r"<link[^>]+type=[\"']application/(rss|atom)\+xml[\"']", re.I
)
HTML_HINT_RE = re.compile(r"<(html|body)[ >]", re.I)

# Слова в теле ленты: если есть, это не RSS, а 200-ответ чужой страницы.
NOT_A_FEED = ["not a feed", "page not found", "404 not found"]


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Проверка живости RSS-лент")
    p.add_argument("--sources", default=str(SOURCES_FILE), help="путь к sources.json")
    p.add_argument("--json", action="store_true", help="вывод в JSON")
    p.add_argument("--only", default="", help="подмножество имён через запятую")
    p.add_argument("--slow", action="store_true", help="timeout 45 секунд")
    p.add_argument("--workers", type=int, default=10, help="потоков")
    return p.parse_args()


def probe(name: str, url: str, timeout: int, max_bytes: int = 200000) -> dict:
    """Возвращает вердикт по одной ленте. Никогда не бросает исключений."""
    row = {"name": name, "url": url, "status": None, "verdict": "", "items": 0,
           "newest": "", "detail": ""}
    try:
        req = urllib.request.Request(
            url,
            headers={
                "User-Agent": UA,
                "Accept": "application/rss+xml, application/atom+xml, application/xml;q=0.9, */*;q=0.8",
            },
        )
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read(max_bytes)
            ctype = resp.headers.get("content-type", "") or ""
            row["status"] = getattr(resp, "status", None)

        body = raw.decode("utf-8", "ignore")

        if any(marker in body[:2000].lower() for marker in NOT_A_FEED):
            row["verdict"] = "not-a-feed"
            row["detail"] = "ответ содержит 'page not found'"
            return row

        n_items = len(ITEM_RE.findall(body))
        if n_items == 0:
            if RSS_LINK_RE.search(body):
                row["verdict"] = "html-with-feed-link"
                row["detail"] = "страница, в ней объявлена лента, автопарсеру не подходит"
            elif HTML_HINT_RE.search(body):
                row["verdict"] = "not-a-feed"
                row["detail"] = f"HTML вместо ленты ({ctype[:40]})"
            else:
                row["verdict"] = "empty"
                row["detail"] = "нет ни item, ни entry"
            return row

        row["items"] = n_items
        m = re.search(r"<(?:pubDate|published|updated)>(?:<!\[CDATA\[)?([^<\]]{8,40})",
                      body, re.I)
        row["newest"] = m.group(1).strip()[:31] if m else ""
        row["verdict"] = "ok" if row["status"] == 200 else "http"
        return row

    except urllib.error.HTTPError as e:
        row["status"] = e.code
        if e.code in (401, 403):
            row["verdict"] = "antibot"
        elif e.code == 429:
            row["verdict"] = "rate-limited"
        elif e.code == 404:
            row["verdict"] = "not-a-feed"
        else:
            row["verdict"] = "http"
        row["detail"] = f"HTTP {e.code}"
        return row
    except urllib.error.URLError as e:
        row["verdict"] = "net"
        row["detail"] = str(e.reason)[:60]
        return row
    except Exception as e:  # noqa: BLE001 - диагностика не должна падать
        row["verdict"] = "error"
        row["detail"] = f"{type(e).__name__}: {str(e)[:50]}"
        return row


VERDICT_MARK = {
    "ok": "OK  ",
    "http": "HTTP",
    "antibot": "BOT ",
    "rate-limited": "429 ",
    "not-a-feed": "FEED",
    "html-with-feed-link": "HTML",
    "empty": "EMPTY",
    "net": "NET ",
    "error": "ERR ",
}


def main() -> int:
    args = parse_args()
    src_path = Path(args.sources)
    if not src_path.exists():
        print(f"Нет {src_path}")
        return 0

    data = json.loads(src_path.read_text(encoding="utf-8"))
    sources = data.get("sources", [])
    if args.only:
        wanted = {w.strip().lower() for w in args.only.split(",") if w.strip()}
        sources = [s for s in sources if s.get("name", "").lower() in wanted]

    timeout = 45 if args.slow else 20
    rows: list[dict] = []
    with ThreadPoolExecutor(max_workers=max(1, args.workers)) as ex:
        futures = [
            ex.submit(probe, s.get("name", "?"), s.get("url", ""), timeout) for s in sources
        ]
        for f in futures:
            rows.append(f.result())

    order = {s.get("name", ""): i for i, s in enumerate(sources)}
    rows.sort(key=lambda r: order.get(r["name"], 999))

    if args.json:
        print(json.dumps(rows, ensure_ascii=False, indent=2))
    else:
        for r in rows:
            mark = VERDICT_MARK.get(r["verdict"], "?")
            extra = f"items={r['items']:3}"
            if r["newest"]:
                extra += f" newest={r['newest']}"
            if r["detail"]:
                extra += f" | {r['detail']}"
            print(f"[{mark}] {r['name'][:34]:34} {r['url'][:58]:58} {extra}")
        healthy = sum(1 for r in rows if r["verdict"] == "ok")
        print("")
        print(f"Лент: {len(rows)}, пригодных: {healthy}, проблемных: {len(rows) - healthy}")
        bad = [r for r in rows if r["verdict"] != "ok"]
        if bad:
            print("")
            print("Требуют внимания:")
            for r in bad:
                print(f" - {r['name']}: {r['verdict']} ({r['detail'] or 'без деталей'})")
    return 0


if __name__ == "__main__":
    sys.exit(main())