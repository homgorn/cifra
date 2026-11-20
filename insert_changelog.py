with open('CHANGELOG.md', 'r', encoding='utf-8') as f:
    content = f.read()

# Find the position after the header separators (after line 16: ---)
# The header ends with multiple --- lines, then the first entry
# We want to insert after the last --- of the header
header_end = content.find('\n## 2026-11-16: сырьё исчерпано')

new_entry = '''## 2026-11-16 (run 2): сырьё исчерпано, выпуск пустой, 32 материала, макс. скор 6

### Что сделано

Прогон новостного цикла ЦИФРА18 за 2026-11-16 по шагам 1-9 из
`prompts/news/run_pipeline_v5.md`. Отчёт по отбору сюжетов:
`research/merch_news/2026-11-16/sources-2026-11-16.md`.

- **Фаза «Измерение источников» пройдена, прогон не останавливался.**
  `fetch_news.py --days 3` вернул 47 лент, живых 45 (The Dieline Awards — HTTP 429, Packaging Gateway — HTTP 403, Print Magazine — HTTP 429),
  деградация 4,3% при пороге 80%. `check_sources.py` дал 47 пригодных и 0 проблемных.
- **Материалов окна: 32, из них новых: 32.** Максимальная оценка — 6.
  Порог по плану: 7. Сюжетов с оценкой не ниже 7 в окне нет вообще.
- **Запасной источник (шаг 2б) исчерпан.** Все 5 записей `calendar_2027`
  (PPAI Expo 2027, Printech 2027, Automate & Elevate 2026, Реклама-2026,
  POPAI Russia Awards 2026) уже покрыты в прогонах 08, 11, 12, 14, 16, 17, 18 октября, 05–15 ноября.
- **Выпуск пустой.** Ни GEO-статья, ни B2B-новость не созданы.
- **Материалы не помечены processed** — ждут следующего окна свежести.

### Сюжеты выпуска

Выпуска нет.

| Решение | Обоснование |
|---|---|
| Не генерировать контент из материалов со скором 1-6 | Правило 2 плана: «ниже 7 не берём» |
| Не искать за пределами дайджеста | Правило 5: работаем по дайджесту и `webfetch` по URL из него |
| Не выдумывать факты | Прямой запрет промпта, лучше пропустить материал |

### Чем проверено

```
python scripts/news/fetch_news.py --days 3         # 47 лент, живых 45, новых 32
python scripts/news/check_sources.py               # 47 пригодных, 0 проблемных
python scripts/news/build_indexes.py               # индексы пересобраны
python scripts/news/validate_news.py               # PASSED
# --mark-processed НЕ запускали: материалов для выпуска нет
```

### Оговорки

- Print Magazine, The Dieline Awards отдают HTTP 429 в `fetch_news.py`,
  Packaging Gateway — HTTP 403. В `check_sources.py` все отвечают штатно.
  По правилу шага 9 порог в 3 прогона подряд не достигнут.
- Правило 10 плана: подготовка дистрибуции в WP, Битрикс, Telegram и VK не входит
  в прогон, все файлы остаются в статусе `draft`.

---

'''

# Insert before the first 2026-11-16 entry
new_content = content[:header_end] + new_entry + content[header_end:]

with open('CHANGELOG.md', 'w', encoding='utf-8') as f:
    f.write(new_content)

print("CHANGELOG updated successfully")