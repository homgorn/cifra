# Wiki: мировые новости мерча, промо и сувенирки

**Проект:** ЦИФРА18 (типография «Цифра», Ижевск)
**Назначение:** мировой опыт по мерчу, корпоративным подаркам, сувенирке
и промо-маркетингу, переведённый в GEO-статьи и B2B-материалы.

## Структура

```
brain/wiki/merch_news/
├── INDEX.md              # этот файл
├── STATUS.md             # живой статус: что происходит и что дальше
├── sources.md            # реестр лент и их статус
├── automation.md         # расписание, команды, регламент
├── digests/              # дайджесты фетча
├── articles/             # GEO-статьи (структура под цитирование ИИ)
└── b2b/                  # B2B-новости для российской аудитории
```

## Счётчики

| Что | Сколько |
|---|---|
| GEO-статей | 89 |
| B2B-новостей | 133 |
| Дайджестов | 36 |
| Лент в реестре | 47 |

## Последние GEO-статьи

- 2026-11-29 · Mark Formelle запустил Multiply fashion: новый логотип, концепция многослойности и ризография в айдентике (Advertology)
- 2026-11-27 · Точка Банк установила в Хлебозаводе шлагбаум, который никогда не опускается: механика метафоры в OOH (Advertology - ru-creative)
- 2026-11-27 · Miami DTG-магазин масштабирует POD до 400 листингов в день на трёх людях через Kornit Atlas Max Plus и GelatoConnect (ScreenPrinting Magazine)
- 2026-11-26 · Точка Банк и агентство Восход установили в Хлебозаводе шлагбаум, который никогда не опускается: механика креативной активации для B2B (Advertology)
- 2026-11-26 · Агентство GG переработало ex-Teleperformance в Sonect: методология ребрендинга с сохранением доли рынка через архетип Мудрец+Маг и генеративную айдентику на букве S (Sostav)

## Как это работает

1. `python scripts/news/fetch_news.py --days 3` собирает сырьё
   из лент `scripts/news/sources.json` в `data/news/raw/` и `data/news/digest/`.
2. Агент по промптам `prompts/news/` пишет GEO-статьи и B2B-новости.
3. `python scripts/news/build_indexes.py` пересобирает индексы и зеркалит дайджесты.
4. `python scripts/news/validate_news.py` проверяет качество (гейт).
5. `python scripts/news/fetch_news.py --mark-processed` закрывает материалы.
6. `python scripts/news/health_check.py` проверяет, что прогон отработал.
7. `python scripts/news/health_report.py --days 30` показывает тренд.
8. `python scripts/news/check_sources.py` проверяет живость лент.

Живой статус контура, а не только счётчики: `merch_news/STATUS.md`.
Регламент, команды и таблица правил контракта: `merch_news/automation.md`.

## Связанные документы

- Спека пайплайна: `specs/020-news-pipeline-v2/`
- Исследование автоматизации: `brain/wiki/research/news_automation/`
- Промпты: `prompts/news/`
- Скрипты: `scripts/news/`
