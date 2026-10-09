# 012. Автопилот мерч-новостей — spec (v2.0)

Статус: **in progress** (2026-10-07).

## Цель

Собирать мировые новости и статьи о мерче, маркетинге сувенирной продукции, корпоративных подарках, промо-индустрии, печать на текстиле. Синтезировать их в SEO-оптимизированные, структурированные под нейросети (answer-first, FAQ, таблицы, JSON-LD-бриф, схема Article/FAQPage/Organization) материалы, складывать в вики `brain/wiki/merch_news/`, а на их основе генерировать короткий B2B-дайджест.

**Полная автоматизация распространения:** автопостинг на WP поддомен (blog.cifra18.rf), на основной сайт (Bitrix cifra18.rf), в Дзен, ВКонтакте (статьи + стена), гостевые посты на профильные площадки для ссылочного профиля.

**GEO/AEO оптимизация:** полная микроразметка (Article, FAQPage, Organization, BreadcrumbList, HowTo), Open Graph, копия статьи в .md для нейронок, knowledge graph (онтологии, интенты, триплеты) для голосового поиска и нейропоиска.

Всё по циклу SDD: spec → plan → tasks → run → validate.

## Вне скоупа

- Оплата/подключение hyper MCP
- Ручная модерация каждого поста (только черновик на подтверждение)
- Платные API синтеза (агент сессии делает это бесплатно)

## Требования

### 1. Источники и сбор
- 14+ лент: PPAI, ASI, Printful, Impressions, Retail Dive, Marketing Dive, vc.ru, Cossa, Retail.ru, New Retail, Sostav, Print Magazine, HubSpot, Practical Ecommerce
- Окно свежести: 7 дней, дедуп по SHA256 URL + семантический дедуп агентом
- Фетч: `scripts/news/fetch_news.py` (RSS/Atom, свой парсер, без внешних зависимостей)
- Фильтр релевантности по маркерам: мерч, промо, корпподарки, сувенирка, брендирование, печать на текстиле, POD

### 2. GEO-статьи (вики + WP + Bitrix + Дзен + VK + гостевые)
Каждая статья:
- H1 с ключевым словом + вопрос/утверждение
- TL;DR (answer-first, 40-80 слов, явный субъект, 1-2 факта)
- H2 как вопросы (Search Intent: Informational, Commercial)
- Key Takeaways (3-5 буллетов)
- Таблица «Цифры со ссылками» (минимум 3 строки)
- FAQ 3-5 вопросов (формулировки как поисковые запросы)
- Раздел «Что это значит для российского бизнеса» (конкретные действия)
- Источники: URL, дата, название, автор
- JSON-LD Article + FAQPage + BreadcrumbList (в frontmatter и отдельный .json)
- Open Graph теги (og:title, og:description, og:image, og:type=article, og:site_name)
- Копия в .md для нейронок (в `brain/wiki/merch_news/articles_md/`)
- Knowledge Graph: сущности, интенты, триплеты (subject-predicate-object) в JSON-LD
- Автор: эксперт Цифры (ИП Данилов / НПП), `sameAs` → LinkedIn, сайт
- Дата публикации и модификации (ISO 8601)
- Тон: эксперт-практик, без воды, человеческий (ai-humanizer + unslop), польза и ценность
- Русский язык, ноль em-dash/en-dash
- Объём: 1500-3000 слов
- Confidence score /10 в frontmatter

### 3. B2B-новости (вики + WP + VK стена + Telegram)
- 300-600 слов
- Заголовок: действие/вывод для читателя
- Суть в 1 предложении
- Контекст (2 абзаца, цифры, ссылки)
- 3-5 конкретных действий для российского бизнеса
- 1-2 честных ограничения
- Источник + дата подготовки

### 4. Распространение (Distribution Pipeline)
| Канал | Формат | Автоматизация | Статус |
|-------|--------|---------------|--------|
| WP поддомен (blog.cifra18.rf) | Полная статья + схема + OG | WP REST API / WP All Import CSV | Планируется |
| Bitrix (cifra18.rf/blog/) | Полная статья + схема | Bitrix REST API | Планируется |
| Яндекс Дзен | Статья (канонический на WP) | Zen API / RSS импорт | Планируется |
| ВКонтакте (статьи) | Полная статья | VK API articles.add | Планируется |
| ВКонтакте (стена) | Анонс + картинка + ссылка | VK API wall.post | Планируется |
| Telegram канал | Анонс + ссылка | Bot API | Планируется |
| Гостевые посты | Адаптированная версия (1500-2000 слов) | Email outreach + CMS постинга | Планируется |

### 5. Валидация и гейты
`scripts/news/validate_news.py` проверяет:
1. Frontmatter: title, date, type, status, confidence, source_url, tags
2. Нет em-dash / en-dash
3. Нет TODO/TBD/заглушек
4. GEO: секции «## Цифры со ссылками», «## FAQ», минимум 4000 символов
5. B2B: минимум 1200 символов, ссылка на источник
6. Дата в имени файла = frontmatter date
7. JSON-LD валиден (validator.schema.org)
8. Open Graph теги присутствуют
9. Knowledge Graph триплеты непустые
10. AI-humanizer score < 30% (unslop + humanizer)
11. Уникальность контента (shingle / эмбеддинги)
12. Ссылки в индексах не битые

### 6. Промпты
- Основной: `prompts/content/merch_news_autopilot_v2.md` (полный цикл)
- Вариант B (лёгкий, еженедельный): только дайджест + 1 действие
- Вариант C (глубокий, ежемесячный): 1 тренд в глубину 2500+ слов, РФ/мир, кейсы, программатик-кластер

### 7. Индексы и вики
- `brain/wiki/merch_news/INDEX.md` — счётчики, последние материалы, ссылки
- `brain/wiki/merch_news/articles/INDEX.md` — список GEO-статей
- `brain/wiki/merch_news/b2b/INDEX.md` — список B2B-новостей
- `brain/wiki/merch_news/digests/INDEX.md` — список дайджестов
- `brain/wiki/merch_news/sources.md` — реестр лент со статусами
- `brain/wiki/merch_news/automation.md` — регламент, команды, cron
- `brain/wiki/INDEX.md` — мастер-индекс обновлён
- `brain/wiki/sessions/YYYY-MM-DD-merch-news.md` — запись сессии

### 8. Исследование автоматизации
- `brain/wiki/research/news_automation/README.md` — архитектуры, варианты, оценка /10
- Настройка расписания в OpenChamber (`schedule.create`)
- Оценка затрат, рисков, что теряется при автоматизации

### 9. Критерии приёмки (v2.0)
- [ ] 3+ GEO-статьи в `brain/wiki/merch_news/articles/` + `.md` копии для нейронок
- [ ] 3+ B2B-новости в `brain/wiki/merch_news/b2b/`
- [ ] 1 B2B-дайджест `b2b_digest_YYYY-MM-DD.md`
- [ ] `news/INDEX.md` и ссылка из родительского INDEX
- [ ] `prompts/content/merch_news_autopilot_v2.md` + 2 варианта (B, C)
- [ ] `research/news_autopilot_research.md` — как автоматизировать, оценено 10-бально
- [ ] `brain/wiki/sessions/2026-10-07-merch-news.md` — сессия записана
- [ ] `tasks.md` обновлён
- [ ] JSON-LD Article + FAQPage + Organization + BreadcrumbList для каждой статьи
- [ ] Open Graph теги в каждом материале
- [ ] Knowledge Graph: сущности, интенты, триплеты (JSON-LD)
- [ ] Скрипты автопостинга: WP REST API, VK API (статьи + стена), Zen API/RSS
- [ ] Пайплайн гостевых постов: поиск площадок → outreach → размещение → трекинг ссылок
- [ ] Валидация зелёная по всем 12 гейтам
- [ ] Расписание OpenChamber: `0 */6 * * *` (каждые 6 часов) с killer-условием `new_relevant >= 3`

## Пример исходника
https://www.printful.com/blog/how-to-market-a-clothing-brand — референс формата (key takeaways, H2-вопросы, FAQ, цитаты со Stats, таблицы через списки).