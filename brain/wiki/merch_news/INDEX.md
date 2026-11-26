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
| GEO-статей | 83 |
| B2B-новостей | 91 |
| Дайджестов | 35 |
| Лент в реестре | 47 |

## Последние GEO-статьи

- 2026-11-29 · Mark Formelle запустил Multiply fashion: новый логотип, концепция многослойности и ризография в айдентике (Advertology)
- 2026-11-26 · Россияне ждут от общепита конкретных действий с упаковкой, а не эко-отчётов, исследование E+ Change & Better by Okkam (Retail.ru News)
- 2026-11-26 · Print-ready упаковка: 12 обязательных проверок перед передачей в производство, чек-лист от GraphicDigits (Medium, print-design (GraphicDigits))
- 2026-11-26 · Otvetdesign × Farforite × ресторан «Блок»: процесс коллаборации по фарфору , архитектурные орнаменты северного модерна в современной эстетике (Advertology, ru-creative (design))
- 2026-11-26 · Okkam HR-платформа «Важная фигура»: сотрудники собирают фигурку из конструктора, механика engagement от R&D+HR (Advertology, ru-creative (creative))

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
