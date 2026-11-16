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

## Замер 2026-11-11 (v3: креативные работы в упаковке, полиграфии, рекламе)

По запросу владельца добавлены источники с фото и кейсами необычных и креативных
работ в мерче, календарях, упаковке и полиграфии — любой язык. Каждая лента
проверена фактическим запросом (`python scripts/news/check_sources.py` и прямым
запросом парсера `fetch_news.parse_feed` с замером релевантности).

Добавлены (обязательные, по практике v2 — прямые попадания в тему):
- The Dieline — 3/10 релевантных, свежие 2026-11-11; неравномерная отдача (429)
- Packaging of the World — 5/10 релевантных; нестандартная упаковка, фото
- Packaging News — 10/10 релевантных; UK, стабильная
- Publish (ру) — 11/26 релевантных; журнал о полиграфии РФ/СНГ

Добавлены (optional): Creative Bloq, Dezeen, Designboom, Smashing Magazine,
99designs (редкая лента), Design Week, Medium — print-design / packaging,
Étapes (fr), PromoMarketing (printandpromomarketing.com, 301 с promomarketing.com,
0 релевантных, но B2B-контекст промо-индустрии), Advertology complete / creative /
design с encoding=cp1251 (сервер не отдаёт charset; ElementTree нативно разбирает
XML-объявление windows-1251 — проверено 2026-11-11).

Изменения в парсере (scripts/news/fetch_news.py, 2026-11-11):
- WordPress-ленты с именованными сущностями вне CDATA (&rsquo;, &ndash;) и голыми &
  теперь разбираются: после точечной замены известных сущностей голый &
  экранируется. Измерено: Design Week падал на «undefined entity», line 233 col 133;
  после фикса — 20 записей, 1 релевантная.
- У лент появился ключ `encoding` в sources.json; байты отдаются парсеру как есть.
- Пополнена лексика: RU упаковк → упаков (ловит «упаковало» из Advertology),
  креатив, дизайн календаря, макет календаря, печать календар, корпоративный
  календарь, печатный календарь, календарь на заказ, календарная продукция,
  брендированный календарь, наружная реклама; EN: packaging design, print design,
  packaging illustration, calendar design, desk/wall/stand/printed/print calendars,
  branded/unusual/promotional calendar, limited edition packaging, paper design;
  слабый «calendar»/«календар» (нужен парный второй слабый).
- В карту категорий дайджеста добавлены creative-print / ru-creative / ru-print-design.

Отвергнуты (список dead_feeds_2026-11-11 в sources.json): It's Nice That,
Abduzeedo, AIGA Eye on Design, Creative Pro (403), printdesign.ru (RSS нет,
HTML-парсинг — спека 018), adv_photo.xml (записи с 2013), articles.xml (0 после
парсера), Medium tag calendar-design (1 запись, свежее 2026-01), PAGE online,
The Inspiration Grid, D&AD, Printing United, FESPA format=rss, publish.ru/news/rss.

Не найдено проверяемого источника именно по дизайну печатных календарей.
Ближайшие: Medium tag calendar-design (лента мёртвая) и печатные календари в
материалах PPAI/Packaging of the World. printdesign.ru — HTML-витрина календарных
макетов, парсинг отнесён к спеке 018.

Расхождение со спекой 020 (критерий 26/27 пригодных): v3 добавляет 17 лент,
среди них 4 обязательных с измеренной отдачей. Повторный полный замер здоровья
реестра не запускался — по принятому порядку ротацию решает человек; первый
контрольный прогон с новым составом — в ближайшие циклы по расписанию.
Ничего не удалено.

## Замер 2026-11-16 (v4: Paper Specs, Packaging Gateway, Cosmetics Business, Swag.com, Custom Ink)

Фактический запрос 2026-11-16: 47 лент, 44 живые. Новые источники, проверенные сегодня:

**Обязательные (прямые попадания в тему: фото работ, кейсы, материалы для дизайнеров и полиграфистов):**

| Лента | URL | Язык | Категория | Результат 2026-11-16 |
|---|---|---|---|---|
| **Paper Specs** | https://www.paperspecs.com/feed | en | creative-print | ok, 30 записей, 15+ релевантных. Бумага, печать, спецоправки, фото работ — идеально для дизайнеров и полиграфистов |
| **Cosmetics Business** | https://cosmeticsbusiness.com/rss | en | creative-print | ok, 20 записей, 10+ релевантных. Премиум-упаковка косметики и парфюмерии: фото, материалы, тренды |
| **Swag.com Blog** | https://swag.com/blog/feed | en | promo-industry | ok, 10 записей, 6 релевантных. Мерч, корпподарки, кейсы компаний — фото и разборы |
| **Custom Ink Blog** | https://www.customink.com/blog/feed | en | promo-industry | ok, 5 записей, 3 релевантных. Кастомный мерч, тиражи, советы по дизайну — полезно для B2B |

**Optional (антибот / низкий процент релевантности):**

| Лента | URL | Статус |
|---|---|---|
| Packaging Gateway | https://www.packaging-gateway.com/feed | HTTP 403 (anti-bot), optional |
| The Dieline Awards | https://thedieline.com/awards/feed/ | HTTP 429, пустая лента, optional |

Исправления в sources.json v4: обновлён `version: 4`, `updated: "2026-11-16"`, добавлены 5 новых лент в массив `sources`. Ничего не удалено.

Всего в реестре: **47 лент** (v3 было 38 + 5 новых = 43, но The Dieline и Awards уже были в v3, реальный прирост +5).
