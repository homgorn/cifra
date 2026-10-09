# SDD: разработка по спецификациям

Этот каталог — единый источник правды о том, **что** строится, **как** и **в каком статусе**.
Правило: никакой код без спеки, никакой деплой без зелёной валидации.

## Цикл

```
spec.md → plan.md → tasks.md → implement → validate → done
```

1. **spec.md** — что делаем и зачем: цель, скоуп, вне скоупа, требования, критерии приёмки.
2. **plan.md** — как делаем: архитектура/подход, чанки, файлы, риски.
3. **tasks.md** — чеклист задач со статусами (`[ ]` / `[x]`). Обновляется по ходу работы.
4. **implement** — скриптами там, где повторяемость важна (сборка данных, правки, деплой).
5. **validate** — гейты перед done: `validate_report.py`, `smoke_wm_js.js`, `validate_worker.py`.

## Спеки

| № | Спека | Статус |
|---|---|---|
| 001 | `001-webmaster-report/` — 10 страниц Вебмастера на сайте отчёта | done |
| 002 | `002-worker-deploy/` — сборка и деплой Cloudflare Worker | ready (ждёт токен) |
| 003 | `003-offline-vendor/` — офлайн-вендоринг Chart.js | done |
| 004 | `004-metrika-analytics/` — разбор выгрузок Метрики, вики, кросс с ВМ | done |
| 005 | `005-yandex-api/` — OAuth + рабочие экспорты API Метрики/Вебмастера | done (токен, 5+8 выгрузок, вики обновлены) |
| 006 | `006-homepage-mega/` — главная-витрина с живыми данными API | done |
| 007 | `007-datalens-dashboards/` — дашборды себе + витрина клиенту | done (заменён на 4 страницы дашбордов на JS) |
| 008 | `008-github/` — git, Pages, Actions-автообновление | done (Actions недоступен, деплой через gh-pages) |
| 009 | `009-metrica-counters/` — разделение счётчиков сайта и карточки, пересборка вики и отчёта | done |
| 010 | `010-serp-beta-export/` — годовые показы, клики и позиции через beta-инструмент Вебмастера | done |
| 011 | `011-verify-and-plan3m/` — проверка цифр, кластеризация запросов, план на 3 месяца, пакет Topvisor | done |
| 012 | `012-merch-news-autopilot/` — сбор и синтез мерч-новостей в вики, B2B-дайджест, промпт автопилота | in progress |
| 013 | `013-merch-news-pipeline/` — инженерный слой: скрипты фетча RSS, валидатор, состояние, расписание | in progress |
| 014 | `014-news-pipeline-hardening/` — разбор пробелов исходного таска, GEO-контракт v2, локальная дата, сезонность | in progress |
| 015 | `015-news-distribution/` — экспорт и публикация статей (WP/Битрикс/соцсети), статус approved, оркестратор | proposed (ждёт доступ к сайту) |
| 016 | `016-news-story-dedup/` — семантический дедуп сюжетов между лентами, кластеры в дайджесте | proposed |
| 017 | `017-news-citability-metrics/` — замер цитируемости статей ИИ (связка с geo_baseline), раз в 2 недели | proposed |
| 018 | `018-news-ru-industry-sources/` — HTML-парсинг российских отраслевых площадок сувенирки без RSS | proposed |
| 019 | `019-news-pipeline-v3/` — единая точка входа, draft-гейт, локальная дата | done |
| 020 | `020-news-pipeline-v2/` — исправленный таск: 27 лент, автогенерация индексов, health-check, календарь как запасной источник | implemented |
| 021 | `021-evergreen-guides/` — вечнозелёный слой гайдов-мастеров (листикл-формат) рядом с новостями | proposed |
| 022 | `022-export-for-publish/` — экспорт статей в HTML + JSON-LD + очередь на утверждение, без доступа к сайту | proposed |
| 023 | `023-source-archive/` — архив первоисточников, честность цитирования, защита от мёртвых ссылок | proposed |
| 024 | `024-news-run-verification/` — верификационный прогон, журнал здоровья, тренд по прогонам | implemented (`health_check.py`, `health_report.py`) |
| 025 | `025-news-contract-hard-gates/` — R2, R6, R10, R11, R14 и `confidence` как FAIL в валидаторе | implemented (валидатор + 13 тест-кейсов) |
| 026 | `026-news-hub-publish/` — новостной хаб на gh-pages, JSON-LD, llms.txt, гейт `approved` | proposed |
| 027 | `027-evergreen-guides-layer/` — вечнозелёные гайды в формате Printful, активирует 021 | proposed |
| 028 | `028-news-citability-loop/` — замер цитируемости пятью контрольными вопросами, активирует 017 | proposed |

## Definition of Done (общий)

- [ ] `python scripts/export/validate_report.py` — PASSED
- [ ] `node scripts/export/smoke_wm_js.js` — SMOKE OK
- [ ] `python scripts/export/validate_worker.py` — PASSED (если менялись ассеты сайта)
- [ ] tasks.md спеки обновлён, сессия в `brain/wiki/sessions/` записана

## Связанные документы

- Сайт отчёта: `reports/cifra18-audit/` (вход `index.html`, 26 страниц)
- Аналитика: `brain/wiki/webmaster_analytics/` (12 MD + 22 CSV),
  `brain/wiki/metrika_analytics/` (8 MD + 10 CSV)
- Отчёт клиенту: `CLIENT_REPORT.md` и `CLIENT_REPORT.docx` (собирается скриптом)
- Данные, которых до сих пор нет: `research/data-needs-deep-research.md` (статусы)
