# 012. Tasks (v2.0)

## Фаза 1: Фундамент и рисёрч
- [x] spec.md (v2.0)
- [x] plan.md (v2.0)
- [ ] Ресерч источников (15+ запросов, субагент + websearch) → `research/news_sources_v2.md`
- [ ] Ресерч платформ автопостинга (WP, Bitrix, VK, Zen, TG, гостевые) → `research/distribution_channels.md`
- [ ] Ресерч Knowledge Graph / AEO для мерч-индустрии → `research/kg_aeo_merch.md`

## Фаза 2: Расширение пайплайна
- [ ] Обновление `fetch_news.py`: семантический дедуп, расширенные маркеры, health check
- [ ] `wp_publisher.py` — WP REST API (posts + ACF + Yoast + schema + OG)
- [ ] `bitrix_publisher.py` — Bitrix REST API
- [ ] `vk_publisher.py` — VK API (articles.add + wall.post)
- [ ] `zen_publisher.py` — Zen RSS/Import
- [ ] `telegram_publisher.py` — Bot API
- [ ] `guest_post_finder.py` — поиск площадок (Ahrefs/Serpstat/serpapi)
- [ ] `guest_post_outreach.py` — email outreach + трекинг
- [ ] `distribution_orchestrator.py` — координирует все паблишеры
- [ ] Обновление `validate_news.py`: +12 гейтов (JSON-LD, OG, KG, humanizer, уникальность)

## Фаза 3: Промпты и синтез
- [ ] Промпт v2 (основной): `prompts/content/merch_news_autopilot_v2.md`
- [ ] Промпт B (лёгкий): `prompts/content/merch_news_autopilot_v2_b.md`
- [ ] Промпт C (глубокий): `prompts/content/merch_news_autopilot_v2_c.md`
- [ ] Промпты для субагентов: researcher, writer, reviewer, distributor

## Фаза 4: Первый полный прогон
- [ ] Фетч 3-5 ключевых статей (webfetch + агенты)
- [ ] 3 GEO-статьи в `brain/wiki/merch_news/articles/` + `.md` копии
- [ ] 3 B2B-новости в `brain/wiki/merch_news/b2b/`
- [ ] 1 B2B-дайджест `b2b_digest_YYYY-MM-DD.md`
- [ ] Валидация `validate_news.py` — зелёная
- [ ] Тестовый посинг на dev (WP staging, VK test group)
- [ ] Индексы вики обновлены (все INDEX.md)
- [ ] Сессия записана в `brain/wiki/sessions/2026-10-07-merch-news.md`

## Фаза 5: Автоматизация и мониторинг
- [ ] OpenChamber schedule: фетч `0 */6 * * *`, синтез при `new_relevant >= 3`
- [ ] Telegram алерты (успех/фейл, метрики)
- [ ] Dashboard метрик (статьи, посты, просмотры, клики, лиды)
- [ ] Refresh protocol: обновление старых статей раз в 60-90 дней
- [ ] `research/news_autopilot_research.md` — итоговое исследование автоматизации с оценками /10

## Инфраструктура (блокеры от владельца)
- [ ] WP поддомен blog.cifra18.rf: тема, ACF, CPT (service_page, material), Yoast/RankMath
- [ ] WP Application Passwords для REST API
- [ ] VK Standalone App: токен с правами articles, wall, photos
- [ ] Zen API / RSS импорт доступ
- [ ] Telegram Bot токен + channel ID
- [ ] Bitrix REST API вебхук / токен
- [ ] Ahrefs/Serpstat API ключ (для гостевых площадок)
- [ ] Email для outreach (отдельный ящик / поддомен)

## Критерии приёмки (из spec v2.0)
- [ ] 3+ GEO-статьи + `.md` копии для нейронок
- [ ] 3+ B2B-новости
- [ ] 1 B2B-дайджест
- [ ] Все INDEX.md обновлены
- [ ] 3 варианта промптов
- [ ] Исследование автоматизации с оценками /10
- [ ] Сессия записана
- [ ] JSON-LD Article + FAQPage + Organization + BreadcrumbList
- [ ] Open Graph теги
- [ ] Knowledge Graph: сущности, интенты, триплеты
- [ ] Скрипты автопостинга (WP, VK, Zen, TG, гостевые)
- [ ] Валидация зелёная по 12 гейтам
- [ ] Расписание OpenChamber настроено