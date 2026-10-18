# Реестр лент: мировые новости мерча и промо

**Обновлён:** 2026-10-18
**Файл-источник:** `scripts/news/sources.json` (версия 2)
**Резервная копия:** `scripts/news/sources.v1-2026-10-07.json` (версия 1, не удалена)
**Проверка:** `python scripts/news/check_sources.py`

Реестр собирался не вручную, а фактическими запросами скриптом. Вердикты:
ok / antibot / rate-limited / not-a-feed / html-with-feed-link / empty / net.
Лента с пометкой `optional` не роняет прогон. Добавление ленты только
после проверки скриптом, ротация решается человеком.

## Проверка 2026-10-18 (прогон новостного цикла)

`check_sources.py`: 27 лент, 27 пригодных, 0 проблемных. Деградации
источников нет, стоп-условие прогона (>80%) не сработало.

Отдельно в момент фетча `Print Magazine` отдал HTTP 429 и не попал в
дайджест, повторная проверка в тот же прогон прошла успешно. Лента не
помечена кандидатом на замену: HTTP 429 на этой ленте наблюдается с 9
октября, но между прогонами лента отвечает, то есть вердикт нестабильный,
а не устойчивый отказ. Три прогона подряд 429 не набралось.

**Важно про ротацию.** Сегодня измерено, что пять лент из группы «дают
ноль» попадают в неё из-за словаря фильтра, а не из-за тематики:
Printful Blog, ASI Central, Impressions, Practical Ecommerce, Hootsuite.
Impressions после правки словаря отдала три материала за один прогон.
Ротировать эти ленты до расширения словаря нельзя.

## Секторные ленты (обязательные, дают основной релевантный поток)

| Лента | URL | Язык | Проверка 2026-10-08 |
|---|---|---|---|
| Printful Blog | https://www.printful.com/blog/feed | en | ok, 5 записей, свежая 2026-10-06 |
| PPAI | https://www.ppai.org/feed/ | en | ok, 10 записей, свежая 2026-10-07 |
| ASI Central | https://asicentral.com/rss | en | ok, 10 записей, свежая 2026-10-01 |
| Impressions | https://www.impressionsmag.com/feed | en | ok, 10 записей, свежая 2026-10-06 |
| ScreenPrinting.com News | https://screenprinting.com/blogs/news.atom | en | ok, 30 записей, 21 релевантная |
| ScreenPrinting Magazine | https://www.screenprintingmag.com/feed | en | ok, свежая 2026-10-08 |
| Contrado Blog | https://www.contrado.com/blog/feed/ | en | ok, 10 записей, 8 релевантных |

## Русскоязычные ленты

| Лента | URL | Проверка 2026-10-08 |
|---|---|---|
| vc.ru | https://vc.ru/rss | ok, 12 записей, свежая 2026-10-08 |
| Cossa | https://www.cossa.ru/rss/ | ok, 20 записей, свежая 2026-10-07 |
| Retail.ru News | https://www.retail.ru/rss/news/ | ok, 28 записей, свежая 2026-10-08 |
| New Retail | https://new-retail.ru/rss/ | ok, 34 записи, свежая 2026-10-08 |
| Sostav | https://www.sostav.ru/rss | ok, 101 запись, свежая 2026-10-08. Переключено с subscribe.ru |

## SEO и AI-слой (для тем цитируемости)

| Лента | URL | Проверка 2026-10-08 |
|---|---|---|
| Search Engine Journal | https://www.searchenginejournal.com/feed | ok, 20 записей, 8 релевантных |
| Ahrefs Blog | https://ahrefs.com/blog/feed | ok, 10 записей, 8 релевантных |
| Semrush Blog | https://www.semrush.com/blog/feed/ | ok, optional, шум |
| Backlinko | https://backlinko.com/feed | ok, лента редкая (7 записей) |

## Общие маркетинговые и ритейл (optional, шумные)

| Лента | URL | Релевантных из свежих |
|---|---|---|
| Marketing Dive | https://www.marketingdive.com/feeds/news/ | 0 |
| MarketingWeek | https://www.marketingweek.com/feed/ | 0 |
| Digiday | https://digiday.com/feed/ | 0 |
| Glossy | https://www.glossy.co/feed | 1 |
| Adweek | https://www.adweek.com/feed/ | 0 |
| Hootsuite Blog | https://blog.hootsuite.com/feed/ | 0 |
| HubSpot Marketing Blog | https://blog.hubspot.com/marketing/rss.xml | 0 |
| Retail Dive | https://www.retaildive.com/feeds/news/ | 1 |
| Practical Ecommerce | https://www.practicalecommerce.com/feed | 0 |
| Nielsen Norman Group | https://www.nngroup.com/feed/rss/ | 3 |
| Print Magazine | https://www.printmag.com/feed/ | 0, отдаёт 429 в fetch, 200 в check |

## Отвергнутые ленты с причинами

Полный список 14 записей в `scripts/news/sources.json`, поле `dead_feeds_2026-10-08`.
Коротко: printandpromo.com, printingimpressions.com, sourcingjournal.com, bof.com
отдают HTML-заглушку вместо ленты; wearablesmag и printweek отдают 403 и сброс
соединения; searchengineland 403; gelato 403; developers.google.com ленты не имеет;
moz.com отвечает, но последняя запись 2021 года.

## Российская сувенирка: RSS не отдаёт

merch100.ru и adverstyle.ru отдают 404 на `/rss`. Каталоги поставщиков
(adverti.ru, pandagifts.ru, 100suvenirov.ru, gifts.dsm.ru) новостей для
редакции не дают, это коммерческие витрины. Вывод подробнее в
`brain/wiki/research/news_automation/2026-10-08_research_ru_sources.md`,
реализация отложена в спеку 018.

## Календарь отраслевых событий

Поле `calendar_2027` в `sources.json`. События известны заранее, поэтому
используются как запасной источник сюжетов в дни с малым числом находок:

| Событие | Даты |
|---|---|
| Automate & Elevate 2026 | 12 ноября 2026, онлайн |
| Реклама-2026 | 27-29 октября 2026, Москва, Крокус |
| PPAI Expo 2027 | 11-14 января 2027, Las Vegas |
| Printech 2027 | 15-18 июня 2027, Москва, Крокус |