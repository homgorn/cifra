# 012. План (v2.0)

## Фаза 1: Фундамент и рисёрч (Week 1)

1. **spec.md → tasks.md** (этот файл и спекa выше)
2. **Ресерч источников**: websearch по "merch marketing 2026 news", "сувенирка маркетинг тренды 2026", "corporate gifting trends 2026", "promotional products industry report 2026", "print on demand trends 2026", субагент (general) на 15+ запросов, сохранение списка URL в `research/news_sources_v2.md`
3. **Рисёрч платформ для автопостинга**: WP REST API, Bitrix REST API, VK API (articles + wall), Zen API/RSS, Telegram Bot API, гостевые площадки (поиск через Ahrefs/Serpstat + ручной отбор)
4. **Рисёрч Knowledge Graph / AEO**: схемы сущностей для мерч-индустрии, интенты (informational/commercial/transactional), триплеты для Industry/Service/Product
5. **Аудит текущего пайплайна**: что работает, что нет, где bottle-neck

## Фаза 2: Расширение пайплайна (Week 1-2)

6. **Обновление fetch_news.py**: 
   - Семантический дедуп (эмбеддинги + кластеризация по темам)
   - Расширенные маркеры релевантности
   - Health check лент (алерты в Telegram при падении)
7. **Создание скриптов автопостинга**:
   - `scripts/news/wp_publisher.py` — WP REST API (posts + ACF + Yoast + schema)
   - `scripts/news/bitrix_publisher.py` — Bitrix REST API
   - `scripts/news/vk_publisher.py` — VK API (articles.add + wall.post)
   - `scripts/news/zen_publisher.py` — Zen RSS/Import
   - `scripts/news/telegram_publisher.py` — Bot API
   - `scripts/news/guest_post_finder.py` — поиск площадок (Ahrefs/Serpstat API + serpapi)
   - `scripts/news/guest_post_outreach.py` — email outreach шаблоны + трекинг
8. **Обновление validate_news.py**: +12 гейтов (JSON-LD, OG, KG, humanizer, уникальность)

## Фаза 3: Промпты и синтез (Week 2)

9. **Промпт v2 (основной)**: `prompts/content/merch_news_autopilot_v2.md` — полный цикл с KG, AEO, distribution
10. **Промпт B (лёгкий)**: `prompts/content/merch_news_autopilot_v2_b.md` — только дайджест
11. **Промпт C (глубокий)**: `prompts/content/merch_news_autopilot_v2_c.md` — monthly deep-dive
12. **Промпты для субагентов**: researcher (15+ запросов), writer (GEO + humanizer), reviewer (валидация), distributor (постинг)

## Фаза 4: Первый полный прогон (Week 2)

13. **Фетч 3-5 ключевых статей** (webfetch + агенты)
14. **Синтез 3 GEO-статей** + 3 B2B-новости + дайджест
15. **Валидация** (validate_news.py — зелёная)
16. **Тестовый посинг** на dev-окружение (WP staging, VK test group)
17. **Индексы вики обновлены** (все INDEX.md)
18. **Сессия записана** в `brain/wiki/sessions/`

## Фаза 5: Автоматизация и мониторинг (Week 3)

19. **Настройка OpenChamber schedule**:
    - Фетч: `0 */6 * * *` (каждые 6 часов)
    - Синтез: только при `new_relevant >= 3`
    - Постинг: после валидации, с задержкой 30 мин
20. **Мониторинг**: алерты в Telegram (успех/фейл, метрики)
21. **Dashboard**: простая страница с метриками (статей, постов, просмотров, кликов, лидов)
22. **Refresh protocol**: обновление старых статей раз в 60-90 дней (AEO freshness)

## Параллельно (можно начать сразу)

- [x] Запустить `scripts/audit/full_catalog_audit.py` → 300+ услуг
- [x] Запустить `scripts/audit/articles_audit.py` → 290 статей
- [x] Запустить `scripts/audit/geo_baseline.py` → AI visibility baseline
- [ ] Передать разработчику `scripts/dev-fixes/bitrix_phase0_fixes.md`
- [ ] Настроить WP поддомен blog.cifra18.rf (тема, ACF, CPT, Yoast/RankMath)
- [ ] Получить API ключи: VK (Standalone app), Zen, Telegram Bot, WP Application Passwords
- [ ] Настроить Ahrefs/Serpstat API для поиска гостевых площадок