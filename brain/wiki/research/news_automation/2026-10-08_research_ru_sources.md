# Источники: российская сувенирка и промо + календарь 2026-2027

**Дата:** 2026-10-08
**Метод:** фактические HTTP-проверки 70+ URL скриптом (результаты приложены),
плюс 3 веб-поиска по российским площадкам и выставкам.
Правило: URL попадает в реестр только если реально отдал RSS с `item`/`entry`.

## Проверенные живые ленты, которые можно добавить

| Лента | URL | items | релевантных | свежая | Вердикт |
|---|---|---|---|---|---|
| ScreenPrinting.com News | https://screenprinting.com/blogs/news.atom | 30 | 21 | 2026-10-07 | секторная, приоритет 1 |
| MarketingWeek | https://www.marketingweek.com/feed/ | 41 | 27 | 2026-10-08 | маркетинг, optional |
| Glossy | https://www.glossy.co/feed | 21 | 7 | 2026-10-08 | fashion/luxury маркетинг, optional |
| Digiday | https://digiday.com/feed/ | 16 | 7 | 2026-10-08 | медиа и креатив, optional |
| Search Engine Journal | https://www.searchenginejournal.com/feed | 20 | 8 | 2026-10-07 | SEO/AEO, приоритет 1 |
| Semrush Blog | https://www.semrush.com/blog/feed/ | 20 | 8 | 2026-10-07 | SEO, optional |
| Ahrefs Blog | https://ahrefs.com/blog/feed | 10 | 8 | 2026-10-06 | исследования с цифрами, приоритет 1 |
| Nielsen Norman Group | https://www.nngroup.com/feed/rss/ | 20 | 3 | 2026-10-02 | UX-исследования, optional |
| Adweek | https://www.adweek.com/feed/ | 11 | 2 | 2026-10-07 | шумный, optional |
| Hootsuite Blog | https://blog.hootsuite.com/feed/ | 11 | 2 | 2026-10-07 | социал-статистика для цитирования, optional |
| Backlinko | https://backlinko.com/feed | 7 | 3 | 2026-09-09 | редкая лента, optional |
| Contrado Blog | https://www.contrado.com/blog/feed/ | 10 | 8 | 2026-10-07 | POD и брендирование, приоритет 1 |
| ScreenPrinting Magazine | https://www.screenprintingmag.com/feed | 11 | 9 | 2026-10-08 | отраслевой журнал, приоритет 1 |
| Sostav (прямая лента) | https://www.sostav.ru/rss | 101 | 1 | 2026-10-08 | заменяет subscribe.ru, приоритет 1 |

Все 14 добавлены в `scripts/news/sources.json` (версия 2). Прежняя версия
сохранена как `sources.v1-2026-10-07.json`.

## Отвергнутые ленты с причинами

| URL | Причина |
|---|---|
| printandpromo.com/rss, /feed | 200, но отдаёт HTML-заглушку, не лента |
| printingimpressions.com/feed/ | то же |
| sourcingjournal.com/feed | то же |
| bof.com/rss | то же |
| merchtoday.com/feed | то же |
| wearablesmag.com/rss | connection reset (WinError 10054) |
| promonews.co.uk/feed | HTTP 522 |
| printweek.com/rss | HTTP 403 |
| searchengineland.com/feed | HTTP 403 |
| developers.google.com/search/blog/rss/ | HTTP 404, ленты нет |
| gelato.com/blog/rss | HTTP 403 |
| printify.com/blog/feed/ | HTTP 404 |
| moz.com/feed | отвечает, но последняя запись 2021 года, мёртвая по сути |
| adweek.com/brand-marketing/feed/ | 200, HTML-заглушка |

## Российская сувенирка: что с RSS, а что нет

**Вывод: российская сувенирная отрасль в RSS не отдаёт.** Проверено:

| Площадка | RSS | Комментарий |
|---|---|---|
| merch100.ru | 404 | RSS нет, нужен HTML-парсинг раздела новостей |
| adverstyle.ru | 404 | RSS нет; сайт на AWS, каталог на 70000 SKU, новостей мало |
| cossa.ru/rss/all | 404 | рабочая лента только `https://www.cossa.ru/rss/` |
| retail.ru/rss/all | 404 | рабочая лента только `https://www.retail.ru/rss/news/` |
| vnedeluxe.ru | DNS не резолвится | домен мёртв |
| top-retail.ru | 200, HTML | нет ленты |
| exposhow.ru | 200, HTML | нет ленты |

**Что работает из российского:** vc.ru, Cossa, Retail.ru News, New Retail,
Sostav (прямая лента). Этих пяти достаточно для B2B-новостей по РФ,
но они дают вторичный релевантный поток: за прогон 2026-10-10-08 пять
русских лент дали 12 релевантных материалов из 204 собранных.

**Вывод для спеки 018 (RU-источники):** HTML-парсинг merch100.ru имеет смысл,
но только как отдельный слой с собственным health-check, потому что у这类
площадок нет контракта формата и они ломаются чаще RSS. Приоритет ниже, чем
расширение секторных зарубежных лент, которые уже дают 65% релевантности.

**Каталоги поставщиков** (adverti.ru, pandagifts.ru, 100suvenirov.ru, gifts.dsm.ru,
opt.gifts, rsd33.ru) новостей для редакции не дают: это коммерческие витрины
с товарами, а не отраслевые новости. Их полезно использовать как источник
данных по ассортименту и ценам, но не как ленту.

## Календарь отраслевых событий

Самое ценное, что даёт B2B-аудитории типографии: закупщик мерча принимает
решение за 3-6 месяцев до выставки.

| Событие | Даты | Площадка | Источник |
|---|---|---|---|
| Automate & Elevate 2026 (AI-саммит промо и печати) | 12 ноября 2026 | онлайн | https://impressionsmagazine.com/uncategorized/automate-elevate-2026-ai-automation-apparel-summit/170749/ |
| Реклама-2026 | 27-29 октября 2026 | Москва, МВЦ Крокус Экспо | https://new-retail.ru/novosti/company/tri_dnya_dlya_riteyla_tehnologii_merch_i_brending_na_reklame_2026/ |
| PPAI Expo 2027, конференция | 11 января 2027 | Las Vegas, Mandalay Bay | https://www.ppai.org/expo |
| PPAI Expo 2027, выставка | 12-14 января 2027 | Las Vegas, Mandalay Bay | https://www.ppai.org/expo |
| Printech 2027 (печать, упаковка, рекламное производство) | 15-18 июня 2027 | Москва, Крокус Экспо | https://www.prgtevent.tech/event-scout/events/printech-2027 |
| Printech 2026 (прошлая) | 16-19 июня 2026 | Москва, Крокус | там же |

**Даты «Сувениры и подарки» 2027 и POPAI Russia Awards 2027 проверить не удалось:**
точных дат в открытых источниках не нашлось, есть только признак приёма заявок
на POPAI RUSSIA AWARDS 2026 (New Retail, 2026-10-07). Материалы пишем с честной
оговоркой «даты уточняются» и ссылкой на первоисточник, выдумывать нельзя.

## Регуляторика: что проверять отдельно

Честный статус: тему обязательной маркировки «Честный ЗНАК» для сувенирной
продукции и полиграфии я в этом прогоне фактически не проверял первоисточниками.
Что известно из дайджеста: статья PPAI про IP-риски POD
(https://www.ppai.org/media-hub/how-print-on-demand-companies-need-to-think-about-ip-infringement/)
релевантна российской типографии напрямую, потому что печать чужого дизайна
и логотипа это тот же класс риска.

**Вывод:** заводить отдельную регуляторную ленту нужно, но не на пустом месте.
Сначала спека 018 с проверяемыми URL из официальных источников:
publication.pravo.gov.ru,честныйзнак.рф, nalog.gov.ru. Пока этих URL нет
в реестре, тему не поднимаем, иначе получим пересказ слухов.

**Уверенность: 8/10** по проверке живых лент (скрипт, фактические запросы),
**6/10** по календарю (даты PPAI и Printech подтверждены страницами организаторов),
**2/10** по регуляторике (не проверялась).