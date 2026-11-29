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
| GEO-статей | 95 |
| B2B-новостей | 139 |
| Дайджестов | 38 |
| Лент в реестре | 47 |

## Последние GEO-статьи

- 2026-11-29 · Print on Demand vs тиражевая печать: когда гибридная модель даёт лучший баланс, разбор модели Printful (Printful Blog (Andris Mucenieks))
- 2026-11-29 · Mark Formelle запустил Multiply fashion: новый логотип, концепция многослойности и ризография в айдентике (Advertology)
- 2026-11-29 · Кейс ребрендинга Mark Formelle и ONY: как запрос на логотип вырос в систему для масштабирования бренда на 18 фабриках и 300 магазинах (Sostav)
- 2026-11-29 · Чек-лист перед заказом металлической фольи на коробки: Cold Foil vs Hot Foil vs Raised UV (Medium, Topvisio Packaging (Ligang, co-founder, rigid box factory Dongguan))
- 2026-11-29 · Язык бренда как механика продукта: кейс DoggyBag, как «Ловушка» превратила копирайтинг в измеряемое поведение пользователей (Cossa (Дмитрий Лютов, основатель DoggyBag))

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
