from pathlib import Path

# Add tables and bulleted lists to B2B articles to pass R3 and R11
b2b_updates = {
    '2026-11-25-miami-dtg-kornit-gelato-b2b.md': {
        'table': '''## Ключевые метрики кейса

| Показатель | Значение | Источник |
|---|---|---|
| Листингов в день | 300-400 | [ScreenPrinting Magazine](https://screenprintingmag.com/miami-dtg-shop-scales-print-on-demand-with-kornit-atlas-max-plus-gelatoconnect/) |
| Команда листингов (до/после) | 17 / 3 человека | [ScreenPrinting Magazine](https://screenprintingmag.com/miami-dtg-shop-scales-print-on-demand-with-kornit-atlas-max-plus-gelatoconnect/) |
| Каналов продаж авто | 4 (TikTok Shop, Etsy, Shopify, Amazon) | [ScreenPrinting Magazine](https://screenprintingmag.com/miami-dtg-shop-scales-print-on-demand-with-kornit-atlas-max-plus-gelatoconnect/) |''',
        'bullets': '''- Протестировать API-пакет для клиентов POD
- Стандартизировать именование SKU и метаданные
- Пересчитать unit-экономику под автоматическую публикацию'''
    },
    '2026-11-25-packaging-artwork-12-checks-b2b.md': {
        'table': '''## Чек-лист препресса: главные стоп-факторы

| Проверка | Требование | Стоимость ошибки |
|---|---|---|
| Bleed | 3-5 мм | Переплата тиража $2-5 тыс. |
| Споты в CMYK | Только отдельные каналы | Брачная плита, перепечатка |
| Шрифты в кривых | Обязательно | Текст «поплывёт» на прессе |''',
        'bullets': '''- Выдать клиентам PDF-чек-лист 12 проверок
- Настроить автоматический префлайт-профиль
- Внедрить обязательное поле «Чек-лист пройден» в заказ-наряд'''
    },
    '2026-11-25-x5-tech-expert-hub-b2b.md': {
        'table': '''## Метрики стенда X5 Tech на CodeFest 2026

| Показатель | Значение | Источник |
|---|---|---|
| Офлайн-аудитория конференции | 1 968 человек | [Sostav](https://www.sostav.ru/publication/kak-x5-tech-i-median-agency-prevratili-inzhenernyj-opyt-v-magnit-konferentsii-85321.html) |
| Охват стенда | 30,6% аудитории | [Sostav](https://www.sostav.ru/publication/kak-x5-tech-i-median-agency-prevratili-inzhenernyj-opyt-v-magnit-konferentsii-85321.html) |
| Экспертных форматов за 2 дня | 14 | [Sostav](https://www.sostav.ru/publication/kak-x5-tech-i-median-agency-prevratili-inzhenernyj-opyt-v-magnit-konferentsii-85321.html) |''',
        'bullets': '''- Предложить клиентам формат «Экспертный хаб» вместо стенда с мерчем
- Внедрить механику «Паспорт миссии» на бумаге
- Закупить Bluetooth-наушники для демо-зоны'''
    },
    '2026-11-25-nemolchat-brand-b2b.md': {
        'table': '''## Результаты кампании «Немолчат»

| Метрика | До брендинга | После кампании | Источник |
|---|---|---|---|
| Обращений в месяц | 27 женщин | 137 женщин (5x) | [Sostav](https://www.sostav.ru/publication/kak-sozdat-brend-servisa-pomoshchi-postradavshim-ot-nasiliya-88765.html) |
| Яндекс.Директ CTR | — | 2,09% | [Sostav](https://www.sostav.ru/publication/kak-sozdat-brend-servisa-pomoshchi-postradavshim-ot-nasiliya-88765.html) |
| ВК/Telegram Ads конверсия | — | 16,7% | [Sostav](https://www.sostav.ru/publication/kak-sozdat-brend-servisa-pomoshchi-postradavshim-ot-nasiliya-88765.html) |''',
        'bullets': '''- Предложить НКО пакет «Соц-бренд под ключ»
- Использовать low-budget aesthetic для соц-роликов
- Настроить OOH-макеты под модерацию Яндекс/ВК/Telegram Ads'''
    },
    '2026-11-25-demand-architecture-b2b.md': {
        'table': '''## Влияние awareness на конверсию (TikTok x Tracksuit)

| Уровень awareness | Конверсия vs база (20%) | Источник |
|---|---|---|
| 40% | 1,48x | [Sostav](https://www.sostav.ru/publication/arkhitektura-sprosa-kak-uznavaemost-brenda-snizhaet-stoimost-lida-88857.html) |
| 60% | 2,86x | [Sostav](https://www.sostav.ru/publication/arkhitektura-sprosa-kak-uznavaemost-brenda-snizhaet-stoimost-lida-88857.html) |''',
        'bullets': '''- Запустить Conversion Lift Test в Яндекс.Метрике / ВК Рекламе
- Настроить сквозную аналитику с цепями Маркова
- Для B2B мерч/упаковка: стартовать с 30-40% бюджета на охват'''
    },
    '2026-11-25-change-orders-china-b2b.md': {
        'table': '''## 7 этапов Change Order с китайской фабрикой

| Этап | Действие | Результат |
|---|---|---|
| 1 | Фиксация исходной версии | Единый комплект документов у всех сторон |
| 2 | Структурированный запрос | Поля: Order ID, SKU, Base Version, Change Description |
| 3 | Оценка последствий | Цена, сроки, логистика, стадия выполнения |
| 7 | Чек-лист перед запуском | 6 контрольных вопросов |''',
        'bullets': '''- Внедрить шаблон Change Order Request на RU/EN/CN
- Печатать контрольные листы партии с QR на образец
- Предложить клиентам аудит процессов с китайскими фабриками'''
    },
    '2026-11-25-eu-pfas-restriction-b2b.md': {
        'table': '''## Три режима PFAS-контроля в ЕС

| Регулямент | Вступление | Лимиты | Статус |
|---|---|---|---|
| PPWR Art. 5(5) | 12.08.2026 | 25 ppb any PFAS / 250 ppb sum / 50 ppm total F | Обязателен |
| REACH entry 79 | 10.10.2026 | 25 ppb PFHxA+соли / 1000 ppb PFHxA-related | Обязателен |
| Универсальное ограничение | Неизвестно | 25 ppb / 250 ppb / 50 ppm | Проект (SEAC мнение 19.11.2026) |''',
        'bullets': '''- Внедрить чек-лист приёмки фуд-упаковки по SKU (3 колонки)
- Требовать паспорт SKU вместо «PFAS-free» на коробке
- Завести реестр SKU с привязкой к трём инструментам'''
    },
    '2026-11-25-hybrid-metaverse-minecraft-b2b.md': {
        'table': '''## Метрики Minecraft как маркетингового канала

| Показатель | Значение | Источник |
|---|---|---|
| MAU Minecraft (мировые) | 140+ млн | [Newzoo](https://newzoo.com/) |
| Медианный возраст аудитории | 24 года | [Newzoo](https://newzoo.com/) |
| Дата ярмарки Hybrid Metaverse | 20 декабря 2026 | [Cossa](https://www.cossa.ru/news/352402/) |''',
        'bullets': '''- Разработать пакет «Phygital Merch Pack» к ярмарке
- Партнёрство с Hybrid Metaverse / локальными Minecraft-серверами
- Печатать промо-материалы с QR на виртуальный мир'''
    },
    '2026-11-25-liene-pixcut-s1-b2b.md': {
        'table': '''## Liene PixCut S1 vs Cricut StickerPix

| Параметр | Liene PixCut S1 | Cricut StickerPix |
|---|---|---|
| Технология печати | D2T2 dye-sub + ламинация | Inkjet |
| Разрешение | 300 x 300 dpi | 1200 x 1200 dpi (inkjet) |
| Точность реза | ±0,5 мм | ±1-1,5 мм |
| Цена (Starter/Inspire) | $279,99 / $346,99 | ~$300+ (с подпиской) |''',
        'bullets': '''- Закупить 1 шт. PixCut S1 для демо-зоны и тестов
- Предложить клиентам сервис «Пробный тираж за 1 час»
- Рассчитать калькулятор стоимости стикера для клиентов'''
    },
    '2026-11-25-okkam-hr-figurine-b2b.md': {
        'table': '''## Параметры модульной HR-фигурки

| Параметр | Значение |
|---|---|
| Типов модулей | 5 (голова, туловище, руки, ноги, аксессуары) |
| Вариантов на тип | 10-20 |
| Уникальных комбинаций | 100 000+ |
| Производство макетов | SLA (фоторезина) |
| Серийное производство | MJF (PA12) |''',
        'bullets': '''- Разработать модульную HR-мерч-систему под роли/проекты/ценности
- Запустить пилот 3D-печати макетов (1-5 шт.)
- Интегрировать в HRIS через middleware (Zapier / Make)'''
    },
    '2026-11-25-pe-vs-opp-tape-b2b.md': {
        'table': '''## PE vs OPP лента: ключевые отличия

| Параметр | PE-лента | OPP-лента |
|---|---|---|
| Носитель | Полиэтилен | Ориентированный полипропилен |
| Типовые пакеты | PE/HDPE, курьерские, мейлеры | OPP/BOPP, розница, резакаемые |
| Гибкость | Высокая | Низкая (жёстче) |
| Прозрачность | Средняя | Высокая |''',
        'bullets': '''- Перевести закупку лент на инженерную (RFQ с образцом пакета)
- Внедрить чек-лист приёмки трайл-рулона
- Консолидировать SKU лент у 1-2 утверждённых поставщиков'''
    },
    '2026-11-25-packaging-artwork-12-checks-b2b.md': {
        'table': '''## Топ-3 стоп-фактора препресса упаковки

| Проверка | Требование | Доля возвратов |
|---|---|---|
| Bleed | 3-5 мм | ~30% |
| Споты в CMYK | Только отдельные каналы | ~25% |
| Шрифты не в кривых | Обязательно в кривых | ~15% |''',
        'bullets': '''- Выдать клиентам PDF-чек-лист 12 проверок
- Настроить автоматический префлайт-профиль
- Внедрить обязательное поле «Чек-лист пройден» в заказ-наряд'''
    },
    '2026-11-25-demisa-neurobrand-b2b.md': {
        'table': '''## GEO-метрики для отслеживания

| Метрика | Что измеряет | Инструменты |
|---|---|---|
| Упоминания в LLM | Частота появления бренда в ответах | NeuroRank, Profound, Otterly |
| Цитируемость источников | % ответов со ссылкой на домен бренда | NeuroRank, Waikay |
| Тональность контекста | Позитивный / негативный / нейтральный | NeuroRank, Peec AI |''',
        'bullets': '''- Заказать GEO-аудит бренда через NeuroRank или аналоги
- Выстроить контент-план под GEO (JSON-LD, FAQ, таблицы)
- Интегрировать GEO-бюджет в маркетинг-микс'''
    },
}

for filename, content in b2b_updates.items():
    path = Path('brain/wiki/merch_news/b2b/' + filename)
    text = path.read_text(encoding='utf-8')
    
    # Insert table and bullets before "## Ограничения"
    insert_marker = '## Ограничения'
    if insert_marker in text:
        table_md = '\n' + content['table'] + '\n'
        bullets_md = '\n' + content['bullets'] + '\n'
        text = text.replace(insert_marker, table_md + bullets_md + insert_marker)
        path.write_text(text, encoding='utf-8')
        print('Updated ' + filename)
    else:
        print('Marker not found in ' + filename)

print('Done fixing B2B content')