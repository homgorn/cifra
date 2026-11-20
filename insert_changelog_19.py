with open('CHANGELOG.md', 'r', encoding='utf-8') as f:
    content = f.read()

# Find the position of the first entry
first_entry_pos = content.find('\n## 2026-11-17:')

new_entry = '''## 2026-11-19: 1 сюжет принят (скор 8) — ПСБ брендбук, GEO + B2B созданы

### Что сделано

Прогон новостного цикла ЦИФРА18 за 2026-11-19 по шагам 1-9 из
`prompts/news/run_pipeline_v5.md`. Отчёт по отбору сюжетов:
`research/merch_news/2026-11-19/sources-2026-11-19.md`.

- **Фаза «Измерение источников» пройдена, прогон не останавливался.**
  `fetch_news.py --days 3` вернул 47 лент, живых 43 (Print Magazine — HTTP 429, The Dieline — HTTP 429, The Dieline Awards — HTTP 429, Packaging Gateway — HTTP 403),
  деградация 8,5% при пороге 80%. `check_sources.py` дал 43 пригодных и 4 проблемных (Impressions — SSL timeout, Glossy — connection error, The Dieline Awards — пустая лента, Packaging Gateway — HTTP 403).
- **Материалов окна: 37, из них новых: 37.** Один сюжет с оценкой ≥7:
  «ПСБ обновил брендбук» (Sostav, скор 8). Остальные 36 — ниже порога.
- **Запасной источник (шаг 2б) исчерпан.** Все 5 записей `calendar_2027`
  уже покрыты в прогонах 08, 11, 12, 14, 16, 17, 18 октября, 05–18 ноября.
- **Сгенерированы:** 1 GEO-статья, 1 B2B-новость. Статус: draft.
- **36 материалов не помечены processed** — ждут следующего окна.

### Сюжеты выпуска

| № | Тема | Источник | Скор | GEO | B2B |
|---|---|---|---|---|---|
| 1 | ПСБ обновил брендбук: концепция рассвета, 4 ценности, 50 градиентов, шрифт, промпты | Sostav | 8 | ✓ | ✓ |

### Чем проверено

```
python scripts/news/fetch_news.py --days 3         # 47 лент, живых 43, новых 37
python scripts/news/check_sources.py               # 43 пригодных, 4 проблемных
python scripts/news/build_indexes.py               # индексы пересобраны
python scripts/news/validate_news.py               # PASSED
# --mark-processed НЕ запускали для 36 отклонённых материалов
```

### Оговорки

- Print Magazine, The Dieline, The Dieline Awards — HTTP 429 в `fetch_news.py`,
  Packaging Gateway — HTTP 403. В `check_sources.py` Impressions — SSL timeout,
  Glossy — connection error, The Dieline Awards — пустая лента, Packaging Gateway — HTTP 403.
  По правилу шага 9 порог в 3 прогона подряд не достигнут.
- Правило 10 плана: подготовка дистрибуции в WP, Битрикс, Telegram и VK не входит
  в прогон, все файлы остаются в статусе `draft`.
- 36 отклонённых материалов не помечены processed — ждут следующего окна свежести.

---

'''

# Insert before the first entry
new_content = content[:first_entry_pos] + new_entry + content[first_entry_pos:]

with open('CHANGELOG.md', 'w', encoding='utf-8') as f:
    f.write(new_content)

print("CHANGELOG updated successfully")