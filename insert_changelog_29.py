with open('CHANGELOG.md', 'r', encoding='utf-8') as f:
    content = f.read()

# Find the position of the first entry
first_entry_pos = content.find('\n## 2026-11-17:')

new_entry = '''## 2026-11-29: 1 сюжет принят (скор 8) — Mark Formelle ребрендинг, GEO + B2B созданы

### Что сделано

Прогон новостного цикла ЦИФРА18 за 2026-11-29 по шагам 1-9 из
`prompts/news/run_pipeline_v5.md`. Отчёт по отбору сюжетов:
`research/merch_news/2026-11-29/sources-2026-11-29.md`.

- **Фаза «Измерение источников» пройдена, прогон не останавливался.**
  `fetch_news.py --days 3` вернул 47 лент, живых 42 (Print Magazine — HTTP 429, MarketingWeek — HTTP 403, The Dieline — HTTP 429, The Dieline Awards — HTTP 429, Packaging Gateway — HTTP 403),
  деградация 10,6% при пороге 80%. `check_sources.py` дал 44 пригодных и 3 проблемных.
- **Материалов окна: 25, из них новых: 25.** Один сюжет с оценкой ≥7:
  «Mark Formelle обновляет визуальный стиль» (Advertology, скор 8). Остальные 24 — ниже порога.
- **Запасной источник (шаг 2б) исчерпан.** Все 5 записей `calendar_2027`
  уже покрыты в прогонах 08, 11, 12, 14, 16, 17, 18 октября, 05–28 ноября.
- **Сгенерированы:** 1 GEO-статья, 1 B2B-новость. Статус: draft.
- **24 материала не помечены processed** — ждут следующего окна свежести.

### Сюжеты выпуска

| № | Тема | Источник | Скор | GEO | B2B |
|---|---|---|---|---|---|
| 1 | Mark Formelle обновляет визуальный стиль: Multiply fashion, ризография, ONY | Advertology | 8 | ✓ | ✓ |

### Чем проверено

```
python scripts/news/fetch_news.py --days 3         # 47 лент, живых 42, новых 25
python scripts/news/check_sources.py               # 44 пригодных, 3 проблемных
python scripts/news/build_indexes.py               # индексы пересобраны
python scripts/news/validate_news.py               # PASSED
# --mark-processed НЕ запускали для 24 отклонённых материалов
```

### Оговорки

- Print Magazine, The Dieline, The Dieline Awards — HTTP 429 в `fetch_news.py`,
  MarketingWeek — HTTP 403, Packaging Gateway — HTTP 403.
  В `check_sources.py` Print Magazine и The Dieline отвечают штатно,
  MarketingWeek — HTTP 403, The Dieline Awards — пустая лента, Packaging Gateway — HTTP 403.
  По правилу шага 9 порог в 3 прогона подряд не достигнут.
- Правило 10 плана: подготовка дистрибуции в WP, Битрикс, Telegram и VK не входит
  в прогон, все файлы остаются в статусе `draft`.
- 24 отклонённых материала не помечены processed — ждут следующего окна свежести.

---

'''

# Insert before the first entry
new_content = content[:first_entry_pos] + new_entry + content[first_entry_pos:]

with open('CHANGELOG.md', 'w', encoding='utf-8') as f:
    f.write(new_content)

print("CHANGELOG updated successfully")