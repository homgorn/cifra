with open('CHANGELOG.md', 'r', encoding='utf-8') as f:
    content = f.read()

# Find the position of the first entry
first_entry_pos = content.find('\n## 2026-11-17:')

new_entry = '''## 2026-11-28: сырьё исчерпано, выпуск пустой, 26 материалов (24 новых), макс. скор 6

### Что сделано

Прогон новостного цикла ЦИФРА18 за 2026-11-28 по шагам 1-9 из
`prompts/news/run_pipeline_v5.md`. Отчёт по отбору сюжетов:
`research/merch_news/2026-11-28/sources-2026-11-28.md`.

- **Фаза «Измерение источников» пройдена, прогон не останавливался.**
  `fetch_news.py --days 3` вернул 47 лент, живых 42 (Print Magazine — HTTP 403, MarketingWeek — HTTP 403, The Dieline — HTTP 429, The Dieline Awards — HTTP 429, Packaging Gateway — HTTP 403),
  деградация 10,6% при пороге 80%. `check_sources.py` дал 42 пригодных и 5 проблемных.
- **Материалов окна: 26, из них новых: 24, уже видели: 2.** Максимальная оценка — 6.
  Порог по плану: 7. Сюжетов с оценкой не ниже 7 в окне нет вообще.
- **Запасной источник (шаг 2б) исчерпан.** Все 5 записей `calendar_2027`
  уже покрыты в прогонах 08, 11, 12, 14, 16, 17, 18 октября, 05–27 ноября.
- **Выпуск пустой.** Ни GEO-статья, ни B2B-новость не созданы.
- **26 материалов не помечены processed** — ждут следующего окна свежести.

### Сюжеты выпуска

Выпуска нет.

| Решение | Обоснование |
|---|---|
| Не генерировать контент из материалов со скором 1-6 | Правило 2 плана: «ниже 7 не берём» |
| Не искать за пределами дайджеста | Правило 5: работаем по дайджесту и `webfetch` по URL из него |
| Не выдумывать факты | Прямой запрет промпта, лучше пропустить материал |

### Чем проверено

```
python scripts/news/fetch_news.py --days 3         # 47 лент, живых 42, новых 24
python scripts/news/check_sources.py               # 42 пригодных, 5 проблемных
python scripts/news/build_indexes.py               # индексы пересобраны
python scripts/news/validate_news.py               # PASSED
# --mark-processed НЕ запускали: материалов для выпуска нет
```

### Оговорки

- Print Magazine, MarketingWeek — HTTP 403 в `fetch_news.py`, The Dieline, The Dieline Awards — HTTP 429, Packaging Gateway — HTTP 403.
  В `check_sources.py` Print Magazine и The Dieline отвечают штатно,
  MarketingWeek — HTTP 403, vc.ru — SSL timeout, New Retail — timeout,
  The Dieline Awards — пустая лента, Packaging Gateway — HTTP 403.
  По правилу шага 9 порог в 3 прогона подряд не достигнут.
- Правило 10 плана: подготовка дистрибуции в WP, Битрикс, Telegram и VK не входит
  в прогон, все файлы остаются в статусе `draft`.
- 26 отклонённых материалов не помечены processed — ждут следующего окна свежести.

---

'''

# Insert before the first entry
new_content = content[:first_entry_pos] + new_entry + content[first_entry_pos:]

with open('CHANGELOG.md', 'w', encoding='utf-8') as f:
    f.write(new_content)

print("CHANGELOG updated successfully")