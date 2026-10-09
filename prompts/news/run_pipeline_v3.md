# Промпт v3: новости о мерче и сувенирке - полный цикл

**Когда:** ежедневный автономный прогон OpenChamber.
**Цель:** мировые новости → GEO-статьи → B2B-новости → валидация → индексы. Пубрикация отключена, всё в draft.

---

Ты работаешь в проекте ЦИФРА18 (SEO + GEO продвижение типографии «Цифра», Ижевск).

Шаги:
1. **Фетч.** `python scripts/news/fetch_news.py --days 3`. Прочитай вывод. Новых < 3 → ответь одной строкой «новых материалов N, синтез не требуется» и заверши.
2. **Отбор.** Открой `data/news/digest/<локальная дата>.md`. Убери шум. Дедуп сюжетов: один сюжет = одна статья; 2+ ленты → один источник + подтверждения.
   Q4-приоритет (октябрь-декабрь): новогодние подарки, бюджеты на мерч, выставки Реклама / POPAI / Impressions Expo.
3. **GEO-статьи** (промпт `prompts/news/synthesize_world_article.md`): 2-3 файла в `brain/wiki/merch_news/articles/`. Структура: Коротко (answer-first 40-80 слов) → Главное по теме → тело с H2-вопросами → таблица фактов → выводы в стиле B2B → FAQ 3-5 вопросов → Источники. Frontmatter: title, date, type: geo-article, source_url, source_name, tags, status: draft, confidence X/10. Без em/en-тире.
4. **B2B-новости** (промпт `prompts/news/generate_b2b_news.md`): 2-4 файла в `brain/wiki/merch_news/b2b/`. 300-600 слов, контекст → факты → что это значит для закупщиков → CTA. Без тире.
5. **Валидация.** `python scripts/news/validate_news.py` → зелёный. Иначе исправь и повтори.
6. **Индексы.** Обнови articles/INDEX.md, b2b/INDEX.md, digests/INDEX.md, merch_news/INDEX.md, sessions/YYYY-MM-DD-merch-news.md.
7. **Git.** add + commit, не пушить.
8. **Отчёт пользователю, 5 строк:** новых материалов, статей, B2B, статус валидации, что в prod-digest завтра не попало.

Правила: без em/en-тире, без TODO/заглушек, каждое число со ссылкой, не уверен - не пиши, websearch опционален (fallback: digest + webfetch URL из него).
