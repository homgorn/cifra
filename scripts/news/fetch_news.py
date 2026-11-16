#!/usr/bin/env python3
"""
Пайплайн мировых новостей по мерчу, сувенирке и промо-маркетингу.

Прогон: читает ленты из scripts/news/sources.json, тянет RSS/Atom,
режет по релевантности, дедуплицирует через data/news/state.json,
складывает сырьё в data/news/raw/<дата>.json и дайджест для агента
в data/news/digest/<дата>.md.

Состояние разделено на два множества:
  seen      материал попадал в дайджест (лонг-дедуп, чтобы не полнить
            дайджест одним и тем же каждый день)
  processed материал уже отработан в статьях или новостях
Флаг new в дайджесте означает «не processed», то есть «ещё ждёт
синтеза». Пометить отработанные: --mark-processed, после синтеза это
делает агент прогона.

Идемпотентен: повтор в тот же день перезаписывает файлы дня, дайджест
не обедняется (все материалы окна остаются, новые помечены).

Упавшая лента не роняет прогон: статус попадает в таблицу здоровья
дайджеста, остальные ленты обрабатываются.

Запуск:
    python scripts/news/fetch_news.py                # окно 7 дней
    python scripts/news/fetch_news.py --days 3       # окно 3 дня
    python scripts/news/fetch_news.py --mark-processed  # после синтеза
"""

import argparse
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path

import requests

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = Path(__file__).resolve().parents[2]
SOURCES_FILE = ROOT / "scripts" / "news" / "sources.json"
STATE_FILE = ROOT / "data" / "news" / "state.json"
RAW_DIR = ROOT / "data" / "news" / "raw"
DIGEST_DIR = ROOT / "data" / "news" / "digest"

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/126.0 Safari/537.36 Cifra18NewsBot/1.0"
)

# Сильные маркеры: хватает одного.
# Правка 2026-10-18 измерением, а не догадкой: в окне 2026-10-15/16 фильтр
# выбросил четыре тематических материала из PPAI и Impressions, потому что
# отраслевая лексика отсутствовала в списке. Реальные пропуски:
#   - "screen print" не ловит написание через дефис "screen-printing";
#   - не было "decorated apparel" и "blank apparel", базовые термины лент;
#   - не было регуляторной лексики "producer responsibility" (SB 707);
#   - не было "patch" и "emblem" (нашивки, шевроны);
#   - не было "recycled content" (сырьё с переработкой).
STRONG_EN = [
    "merch", "promotional product", "promotional products", "corporate gift",
    "corporate gifts", "branded merchandise", "custom apparel", "swag",
    "print-on-demand", "print on demand", "screen print", "embroidery",
    "giveaway", "branded", "souvenir", "apparel decoration", "promo industry",
    "custom t-shirt", "custom hoodie", "drinkware", "tote bag", "gift box",
    "packaging", "personalization", "personalisation", "dtg", "dtf",
    # добавлено 2026-10-18, каждый термин закрывает измеренный пропуск
    "screen-printing", "screenprinting", "decorated apparel", "blank apparel",
    "patch", "patches", "emblem", "producer responsibility", "textile epr",
    "recovery act", "recycled content", "recycled fiber", "recycled fabric",
    "sublimation", "decal",
    # добавлено 2026-11-11: сильные маркеры для креативных лент (дизайн упаковки,
    # креатив в печати, печатные календари). Каждый термин закрывает измеренный
    # пропуск ядра «мерч/полиграфия» в креативных заголовках:
    "packaging design", "print design", "packaging illustration",
    "calendar design", "desk calendar", "wall calendar", "stand calendar",
    "printed calendar", "print calendar", "branded calendar", "unusual calendar",
    "limited edition packaging", "paper design", "promotional calendar",
]
STRONG_RU = [
    "мерч", "мерча", "мерчу", "сувенир", "сувенирк", "корпоративн",
    "подарк", "брендирован", "брендировани", "бренд", "брендинг",
    "фирменн", "айдентик", "промо", "печать на", "футболк", "худи",
    "кружк", "шоппер", "блокнот", "логотип на", "спецодежд", "упаков",
    "полиграф", "типограф", "бейдж", "значк", "брелок", "термокружк",
    "стикерпак",
    # добавлено 2026-11-11: RU-лексика креатива и печатных календарей
    # (измеренный пропуск: креативные заголовки Advertology без этих слов якорились в ноль)
    "креатив", "дизайн календаря", "макет календаря", "печать календар",
    "корпоративный календарь", "печатный календарь", "календарь на заказ",
    "календарная продукция", "брендированный календарь", "наружная реклама",
]

# Слабые маркеры: только в паре с контекстом.
WEAK_EN = ["printing", "packaging", "brand", "gift", "tshirt", "t-shirt",
           # добавлено 2026-11-11: календарь как слабый контекст-маркер (нужен парный второй)
           "calendar"]
WEAK_RU = ["печат", "подарочн", "аксессуар", "наклейк", "календар"]


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Сбор мировых новостей о мерче и промо")
    p.add_argument("--days", type=int, default=7, help="окно свежести в днях")
    p.add_argument("--sources", default=str(SOURCES_FILE), help="путь к sources.json")
    p.add_argument(
        "--mark-processed",
        action="store_true",
        help="пометить материалы из raw/<сегодня>.json как отработанные (после синтеза)",
    )
    return p.parse_args()


def local_date_str() -> str:
    """Локальная дата прогона для имён файлов.

    Дайджест и raw именуются по локальной дате запуска, а не по UTC:
    прогон утром 2026-10-08 по местному времени должен давать файл
    2026-10-08.md, иначе дайджест вечно «вчерашний» (спека 014, пункт 6).
    Временные метки внутри файлов остаются UTC ISO.
    """
    return datetime.now().astimezone().strftime("%Y-%m-%d")


def mark_processed() -> int:
    """Помечает материалы сегодняшнего raw как обработанные статьями."""
    date_str = local_date_str()
    raw_path = RAW_DIR / f"{date_str}.json"
    if not raw_path.exists():
        print(f"Нет {raw_path}, нечего помечать")
        return 1
    raw = load_json(raw_path, {"items": []})
    state = load_json(STATE_FILE, {"seen": {}, "processed": {}})
    processed: dict = state.get("processed", {})
    n = 0
    for it in raw.get("items", []):
        if it.get("hash") and not processed.get(it["hash"]):
            processed[it["hash"]] = date_str
            n += 1
    state["processed"] = processed
    state["updated"] = datetime.now(timezone.utc).isoformat()
    save_json(STATE_FILE, state)
    print(f"Помечено отработанными: {n}. Всего processed: {len(processed)}")
    return 0


def load_json(path: Path, default: dict) -> dict:
    if path.exists():
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except Exception:
            return default
    return default


def save_json(path: Path, payload) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8"
    )


def item_hash(link: str) -> str:
    return hashlib.sha256(link.strip().lower().encode("utf-8")).hexdigest()[:20]


def relevance_score(title: str, summary: str) -> int:
    text = f"{title} {summary}".lower()
    score = 0
    for kw in STRONG_EN + STRONG_RU:
        if kw in text:
            score += 2
    weak_hits = sum(1 for kw in WEAK_EN + WEAK_RU if kw in text)
    if weak_hits >= 2:
        score += 1
    return score


def parse_date(raw: str | None) -> datetime | None:
    if not raw:
        return None
    raw = raw.strip()
    try:
        dt = parsedate_to_datetime(raw)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return dt
    except Exception:
        pass
    try:
        dt = datetime.fromisoformat(raw.replace("Z", "+00:00"))
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return dt
    except Exception:
        return None


def strip_tags(text: str) -> str:
    text = re.sub(r"<[^>]+>", " ", text or "")
    text = re.sub(r"&\w+;", " ", text)
    # Тире из чужих лент нормализуются на входе: правило проекта
    # распространяется и на дайджест, иначе валидатор спотыкается
    # о чужой текст.
    text = text.replace("\u2014", "-").replace("\u2013", "-")
    return re.sub(r"\s+", " ", text).strip()


def local_name(tag: str) -> str:
    return tag.rsplit("}", 1)[-1].lower()


def _replace_wp_entities(text: str) -> str:
    """Заменяет именованные HTML-сущности на числовые/юникод.

    WordPress-ленты отдают &rsquo;, &ndash; и т.п. вне CDATA, что роняет строгий
    разбор XML. Измерено 2026-11-11: лента Design Week падала на undefined entity.
    Неизвестные/чужие сущности не трогаем."""
    import html.entities

    text = re.sub(r"^<\?xml[^>]*\?>", "", text)

    def repl(m):
        name = m.group(1)
        code = html.entities.html5.get(name + ";")
        if not code:
            return m.group(0)
        return code

    text = re.sub(r"&([A-Za-z][A-Za-z0-9]*);", repl, text)
    # голые & вне валидных сущностей — экранируем (измерено на Design Week:
    # «Pentagram creates paired identities...brand identity & ...»)
    text = re.sub(r"&(?!(?:amp|lt|gt|quot|apos);|#[0-9]+;|#x[0-9a-fA-F]+;)", "&amp;", text)
    return text


def parse_feed(body: bytes, encoding_hint: str | None) -> list[dict]:
    """Разбирает RSS 2.0 и Atom без внешних зависимостей."""
    items: list[dict] = []
    try:
        root = ET.fromstring(body)
    except ET.ParseError:
        # WordPress-сущности вне CDATA — частый случай; чиним точечно и пробуем ещё раз.
        try:
            root = ET.fromstring(_replace_wp_entities(body.decode("utf-8", "replace")))
        except ET.ParseError:
            return items

    for node in root.iter():
        name = local_name(node.tag)
        if name not in ("item", "entry"):
            continue
        data = {"title": "", "link": "", "summary": "", "date_raw": ""}
        for child in node:
            cname = local_name(child.tag)
            text = (child.text or "").strip()
            if cname == "title" and not data["title"]:
                data["title"] = strip_tags(text)
            elif cname == "link":
                href = child.attrib.get("href")
                if href and not data["link"]:
                    data["link"] = href
                elif text.startswith("http") and not data["link"]:
                    data["link"] = text
            elif cname in ("description", "summary") and not data["summary"]:
                data["summary"] = strip_tags(text)
            elif cname in ("encoded", "content") and not data["summary"]:
                data["summary"] = strip_tags(text)
            elif cname in ("pubdate", "published", "updated", "date") and not data["date_raw"]:
                data["date_raw"] = text
        if data["title"] and data["link"]:
            items.append(data)
    return items


def decode_body(resp: requests.Response, url: str, encoding_hint: str | None = None) -> bytes:
    if encoding_hint:
        # явная кодировка в sources.json (например, cp1251 у Advertology) — только
        # маркировка доверия к ленте: байты отдаём парсеру как есть, XML-объявление
        # windows-1251 разбирается ElementTree нативно (проверено 2026-11-11).
        _ = encoding_hint
        return resp.content
    if resp.encoding is None or resp.encoding.lower() in ("iso-8859-1", "ascii"):
        # requests часто угадывает неверно; берём charset из заголовка или UTF-8.
        ctype = resp.headers.get("Content-Type", "")
        m = re.search(r"charset=([\w-]+)", ctype, re.I)
        resp.encoding = m.group(1) if m else ("koi8-r" if "subscribe.ru" in url else "utf-8")
    try:
        return resp.content.decode(resp.encoding, errors="replace").encode("utf-8")
    except Exception:
        return resp.content


def fetch_source(src: dict, seen: set[str], processed: set[str], cutoff: datetime) -> tuple[list[dict], dict]:
    health = {
        "name": src["name"],
        "url": src["url"],
        "status": "ok",
        "found": 0,
        "fresh": 0,
        "relevant": 0,
        "new": 0,
        "error": "",
    }
    out: list[dict] = []
    try:
        # Ретраи: у части лент (vc.ru, Cossa, Retail.ru) наблюдались
        # разовые таймауты и сбросы соединения, со второй попытки отвечают.
        resp = None
        last_err: Exception | None = None
        for _attempt in range(3):
            try:
                resp = requests.get(
                    src["url"],
                    timeout=25,
                    headers={"User-Agent": UA, "Accept": "application/rss+xml, application/atom+xml, application/xml, text/xml, */*"},
                )
                break
            except Exception as e:
                last_err = e
        if resp is None:
            raise last_err if last_err else RuntimeError("no response")
        if resp.status_code != 200:
            health["status"] = "http"
            health["error"] = f"HTTP {resp.status_code}"
            return out, health
        body = decode_body(resp, src["url"], src.get("encoding"))
        items = parse_feed(body, src.get("encoding"))
        health["found"] = len(items)
        limit = int(src.get("limit", 15))
        for item in items[:limit]:
            dt = parse_date(item["date_raw"])
            if dt is not None and dt < cutoff:
                continue
            health["fresh"] += 1
            score = relevance_score(item["title"], item["summary"][:400])
            if score <= 0:
                continue
            health["relevant"] += 1
            h = item_hash(item["link"])
            is_new = h not in processed
            if is_new:
                health["new"] += 1
                seen.add(h)
            out.append(
                {
                    "hash": h,
                    "title": item["title"],
                    "link": item["link"],
                    "summary": item["summary"][:500],
                    "date": dt.isoformat() if dt else "",
                    "source": src["name"],
                    "category": src.get("category", ""),
                    "lang": src.get("lang", ""),
                    "score": score,
                    "is_new": is_new,
                }
            )
    except Exception as e:
        health["status"] = "error"
        health["error"] = f"{type(e).__name__}: {e}"[:200]
    return out, health


def build_digest(date_str: str, items: list[dict], healths: list[dict], window: int) -> str:
    lines: list[str] = []
    lines.append(f"# Дайджест мировых новостей по мерчу и промо, {date_str}")
    lines.append("")
    new_count = sum(1 for it in items if it["is_new"])
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    lines.append(f"Собрано: {now}. Окно свежести: {window} дн. "
                 f"Материалов после фильтра: {len(items)}, из них новых: {new_count}.")
    lines.append("")

    lines.append("## Здоровье лент")
    lines.append("")
    lines.append("| Лента | Статус | Найдено | Свежих | Релевантных | Новых | Комментарий |")
    lines.append("|---|---|---|---|---|---|---|")
    for h in healths:
        status = h["status"]
        mark = {"ok": "ok", "http": "http", "error": "error"}.get(status, status)
        lines.append(
            f"| {h['name']} | {mark} | {h['found']} | {h['fresh']} | {h['relevant']} | {h['new']} | {h['error']} |"
        )
    lines.append("")

    if not items:
        lines.append("Новых релевантных материалов нет. Это нормальный результат: "
                     "окно свежести уже исчерпано предыдущими прогонами.")
        lines.append("")
        return "\n".join(lines)

    by_cat: dict[str, list[dict]] = {}
    for it in items:
        by_cat.setdefault(it["category"] or "other", []).append(it)

    order = [
        ("print-on-demand", "Print-on-demand и кастомизация"),
        ("promo-industry", "Промо-индустрия и сувенирка"),
        ("decorating", "Декорирование текстиля"),
        ("print-design", "Печать и дизайн"),
        ("creative-print", "Креатив: упаковка, календари, необычные работы"),
        ("ru-creative", "Русский креатив и реклама"),
        ("ru-print-design", "Русская полиграфия и дизайн"),
        ("marketing", "Маркетинг"),
        ("retail", "Ритейл"),
        ("ecommerce", "E-commerce"),
        ("ru-marketing", "Русский маркетинг"),
        ("ru-retail", "Русский ритейл"),
        ("ru-business", "Русский бизнес"),
        ("other", "Прочее"),
    ]
    used = set()
    for key, label in order:
        group = by_cat.get(key)
        if not group:
            continue
        used.add(key)
        lines.append(f"## {label}")
        lines.append("")
        group.sort(key=lambda x: (-x["score"], x["date"]), reverse=False)
        for it in group:
            d = it["date"][:10] if it["date"] else "дата не указана"
            flag = "new" if it["is_new"] else "seen"
            lines.append(f"### [{it['title']}]({it['link']})")
            lines.append(f"- Источник: {it['source']} | Дата: {d} | Скор: {it['score']} | {flag}")
            if it["summary"]:
                lines.append(f"- {it['summary'][:400]}")
            lines.append("")
    for key, group in by_cat.items():
        if key in used:
            continue
        lines.append(f"## {key}")
        lines.append("")
        for it in group:
            d = it["date"][:10] if it["date"] else "дата не указана"
            lines.append(f"### [{it['title']}]({it['link']})")
            lines.append(f"- Источник: {it['source']} | Дата: {d} | Скор: {it['score']}")
            lines.append("")
    return "\n".join(lines)


def main() -> int:
    args = parse_args()
    if args.mark_processed:
        return mark_processed()

    date_str = local_date_str()
    cutoff = datetime.now(timezone.utc) - timedelta(days=args.days)

    sources_cfg = load_json(Path(args.sources), {})
    sources = sources_cfg.get("sources", [])
    if not sources:
        print(f"Нет лент в {args.sources}")
        return 1

    state = load_json(STATE_FILE, {"seen": {}, "processed": {}})
    seen: set[str] = set(state.get("seen", {}).keys())
    processed: set[str] = set(state.get("processed", {}).keys())

    all_items: list[dict] = []
    healths: list[dict] = []
    for src in sources:
        items, health = fetch_source(src, seen, processed, cutoff)
        all_items.extend(items)
        healths.append(health)
        mark = {"ok": "OK ", "http": "HTTP", "error": "ERR "}.get(health["status"], "?")
        print(f"[{mark}] {src['name']}: found={health['found']} fresh={health['fresh']} "
              f"relevant={health['relevant']} new={health['new']} {health['error']}")

    all_items.sort(key=lambda x: x["date"], reverse=True)

    # Слияние, а не перезапись: виденное ранее остаётся в состоянии.
    today = local_date_str()
    seen_map = state.get("seen", {})
    for h in seen:
        seen_map.setdefault(h, today)
    state["seen"] = seen_map
    state["updated"] = datetime.now(timezone.utc).isoformat()
    save_json(STATE_FILE, state)

    raw = {
        "date": date_str,
        "collected_at": datetime.now(timezone.utc).isoformat(),
        "window_days": args.days,
        "items": all_items,
        "health": healths,
    }
    save_json(RAW_DIR / f"{date_str}.json", raw)

    digest = build_digest(date_str, all_items, healths, args.days)
    DIGEST_DIR.mkdir(parents=True, exist_ok=True)
    (DIGEST_DIR / f"{date_str}.md").write_text(digest, encoding="utf-8")

    ok = sum(1 for h in healths if h["status"] == "ok")
    new_count = sum(1 for it in all_items if it["is_new"])
    print("")
    print(f"Лент: {len(sources)}, живых: {ok}. "
          f"Материалов окна: {len(all_items)}, из них новых (ждут синтеза): {new_count}.")
    print(f"Дайджест: {DIGEST_DIR / (date_str + '.md')}")
    print(f"Сырьё:   {RAW_DIR / (date_str + '.json')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
