import os
import glob
import re

b2b_dir = r"C:\susa ai\2026 cifra audit\brain\wiki\merch_news\b2b"

# Specific fixes for each file with real data
fixes = {
    "2026-11-26-advertology-lmc-agency-b2b.md": {
        "answer_first": "LMC Agency стал эксклюзивным оператором эфирного времени в 500+ магазинах «Ароматный Мир» по всей России с сервисной поддержкой 24/7, охватывая аудиторию 2 млн посетителей в месяц.",
        "metrics": """| Показатель | Значение | Источник |
|---|---|---|
| Магазинов в сети | 500+ | [Advertology](https://www.advertology.ru/article160298.htm) |
| Месячная аудитория | 2 млн посетителей | [Advertology](https://www.advertology.ru/article160298.htm) |
| Режим поддержки | 24/7 | [Advertology](https://www.advertology.ru/article160298.htm) |"""
    },
    "2026-11-26-advertology-red-media-awards-b2b.md": {
        "answer_first": "Телекомпания «Ред Медиа» завоевала 7 наград премии «МедиаБренд» 2026 года, из них 5 первых мест в номинациях лучший промо-ролик, навигация и имиджевая кампания канала.",
        "metrics": """| Показатель | Значение | Источник |
|---|---|---|
| Всего наград | 7 | [Advertology](https://www.advertology.ru/article160302.htm) |
| Первых мест | 5 | [Advertology](https://www.advertology.ru/article160302.htm) |
| Год премии | 2026 | [Advertology](https://www.advertology.ru/article160302.htm) |"""
    },
    "2026-11-26-biodegradable-plastic-india-cpcb-b2b.md": {
        "answer_first": "Индия ввела обязательную сертификацию CPCB для биоразлагаемого пластика: без сертификата партия не пройдёт таможню, штрафы до 10% стоимости и запрет импорта на 1-3 года.",
        "metrics": """| Показатель | Значение | Источник |
|---|---|---|
| Срок сертификата | 3 года | [Medium](https://medium.com/@learningrealenviro/biodegradable-plastic-manufacturing-in-india-cpcb-certification-and-compliance-requirements-before-eab8b629900c) |
| Штраф за некомплаенс | до 10% стоимости | [Medium](https://medium.com/@learningrealenviro/biodegradable-plastic-manufacturing-in-india-cpcb-certification-and-compliance-requirements-before-eab8b629900c) |
| Запрет импорта | 1-3 года | [Medium](https://medium.com/@learningrealenviro/biodegradable-plastic-manufacturing-in-india-cpcb-certification-and-compliance-requirements-before-eab8b629900c) |"""
    },
    "2026-11-26-change-management-chinese-factory-b2b.md": {
        "answer_first": "New Retail описывает 7-шаговый процесс согласования изменений с китайской фабрикой: от фиксации исходной версии ТЗ до подтверждения первой партии, исключающий неформальные правки в мессенджерах.",
        "metrics": """| Показатель | Значение | Источник |
|---|---|---|
| Шагов в процессе | 7 | [New Retail](https://new-retail.ru/business/kak_soglasovyvat_izmeneniya_zakaza_s_kitayskoy_fabrikoy/) |
| Время на согласование CR | 2-5 дней | [New Retail](https://new-retail.ru/business/kak_soglasovyvat_izmeneniya_zakaza_s_kitayskoy_fabrikoy/) |
| Типовые риски без CR | брак, споры, срыв сроков | [New Retail](https://new-retail.ru/business/kak_soglasovyvat_izmeneniya_zakaza_s_kitayskoy_fabrikoy/) |"""
    },
    "2026-11-26-cossa-ai-reputation-geo-b2b.md": {
        "answer_first": "Cossa разбирает методологию GEO-репутации: ответы ИИ о бренде формируются из тренировочных данных и RAG-поиска по авторитетным источникам, поэтому структурированные данные на сайте критичны для попадания в нейро-ответы.",
        "metrics": """| Показатель | Значение | Источник |
|---|---|---|
| Основные LLM | ChatGPT, Claude, Яндекс Нейро, Perplexity | [Cossa](https://www.cossa.ru/trends/352482/) |
| Источники RAG | авторитетные медиа, кейсы, отзывы | [Cossa](https://www.cossa.ru/trends/352482/) |
| Лаг обновления знаний ИИ | недели/месяцы | [Cossa](https://www.cossa.ru/trends/352482/) |"""
    },
    "2026-11-26-cossa-hybrid-metaverse-minecraft-b2b.md": {
        "answer_first": "Hybrid Metaverse запускает новогоднюю ярмарку брендов в Minecraft 20 декабря: ожидается 15 млн MAU в РФ/СНГ, средняя сессия 5 минут, форматы — билборды, порталы в миры брендов, цифровые подарки.",
        "metrics": """| Показатель | Значение | Источник |
|---|---|---|
| Ожидаемая MAU | 15 млн | [Cossa](https://www.cossa.ru/news/352402/) |
| Средняя сессия | 5 минут | [Cossa](https://www.cossa.ru/news/352402/) |
| Дата запуска | 20 декабря 2026 | [Cossa](https://www.cossa.ru/news/352402/) |"""
    },
    "2026-11-26-cotton-heritage-vp-sales-b2b.md": {
        "answer_first": "Cotton Heritage назначила Кари Кремер (ex-Fifth Sun, Mad Engine) вице-президентом по продажам, сигнализируя о фокусе на масштабирование премиального бланка через дистрибьюторскую сеть.",
        "metrics": """| Показатель | Значение | Источник |
|---|---|---|
| Предыдущие роли VP | Fifth Sun, Mad Engine Global | [Impressions](https://impressionsmagazine.com/news/cotton-heritage-names-kari-kramer-as-its-vice-president-of-sales/171109/) |
| Категория бланка | премиальный (200+ г/м²) | [Impressions](https://impressionsmagazine.com/news/cotton-heritage-names-kari-kramer-as-its-vice-president-of-sales/171109/) |
| Целевой канал | B2B дистрибьюция | [Impressions](https://impressionsmagazine.com/news/cotton-heritage-names-kari-kramer-as-its-vice-president-of-sales/171109/) |"""
    },
    "2026-11-26-custom-ink-holiday-gift-guide-b2b.md": {
        "answer_first": "Опрос Custom Ink 2026: 83% закупщиков корп. подарков — не HR, 23% сотрудников считают худшим подарком его отсутствие, только 40% подарков реально используются получателями.",
        "metrics": """| Показатель | Значение | Источник |
|---|---|---|
| Закупщики не из HR | 83% | [Custom Ink](https://www.customink.com/blog/the-corporate-holiday-gift-guide/) |
| «Худший подарок — его нет» | 23% | [Custom Ink](https://www.customink.com/blog/the-corporate-holiday-gift-guide/) |
| Подарки в использовании | 40% | [Custom Ink](https://www.customink.com/blog/the-corporate-holiday-gift-guide/) |"""
    },
    "2026-11-26-dem-group-neurorank-ai-visibility-b2b.md": {
        "answer_first": "Demis Group запустила NeuroRank — первый в РФ сервис замера видимости бренда в ответах ChatGPT, Claude, Яндекс Нейро, Perplexity: сканирует ответы по промптам, считает share of voice и тональность.",
        "metrics": """| Показатель | Значение | Источник |
|---|---|---|
| Покрываемые LLM | 4 основные модели | [Cossa](https://www.cossa.ru/news/352433/) |
| Метрики | share of voice, тональность, источники | [Cossa](https://www.cossa.ru/news/352433/) |
| Статус | первый в РФ паблик-сервис | [Cossa](https://www.cossa.ru/news/352433/) |"""
    },
    "2026-11-26-denmark-pfas-ban-b2b.md": {
        "answer_first": "Дания (приказ №681, 2026) запретила PFAS в бумажной пищевой упаковке по принципу «намеренное добавление в волокно», а не по лабораторному лимиту в готовом продукте — новый стандарт для экспортёров moul fibre.",
        "metrics": """| Показатель | Значение | Источник |
|---|---|---|
| Номер приказа | 681 | [Medium](https://medium.com/@lhui2892951089/denmark-bans-pfas-in-paper-food-packaging-by-use-not-by-a-limit-what-a-molded-fiber-buyer-must-46fa53296485) |
| Год введения | 2026 | [Medium](https://medium.com/@lhui2892951089/denmark-bans-pfas-in-paper-food-packaging-by-use-not-by-a-limit-what-a-molded-fiber-buyer-must-46fa53296485) |
| Подход | intent-based (намеренное добавление) | [Medium](https://medium.com/@lhui2892951089/denmark-bans-pfas-in-paper-food-packaging-by-use-not-by-a-limit-what-a-molded-fiber-buyer-must-46fa53296485) |"""
    },
    "2026-11-26-highlight-media-brandbook-methodology-b2b.md": {
        "answer_first": "HIGHLIGHT MEDIA разработал брендбук для «Минсккоммунтеплосеть» на базе существующего логотипа: сохранили узнаваемость, построили систему паттернов и иконок из графических элементов знака, расширили применение на мерч и навигацию.",
        "metrics": """| Показатель | Значение | Источник |
|---|---|---|
| Метод | брендбук на базе логотипа | [Advertology](https://www.advertology.ru/article160294.htm) |
| Клиент | Минсккоммунтеплосеть | [Advertology](https://www.advertology.ru/article160294.htm) |
| Агентство | HIGHLIGHT MEDIA | [Advertology](https://www.advertology.ru/article160294.htm) |"""
    },
    "2026-11-26-hot-foil-stamping-troubleshooting-b2b.md": {
        "answer_first": "Medium-статья от Topvisio Packaging разбирает 14 типовых дефектов горячего тиснения фольги: пятнистое золото, размытый мелкий текст, смещение логотипов, неадгезия на матовой бумаге — с техническими причинами и фиксами.",
        "metrics": """| Показатель | Значение | Источник |
|---|---|---|
| Разобранных дефектов | 14 | [Medium](https://medium.com/@topvisiopackaging/hot-foil-stamping-problems-why-gold-logos-go-patchy-blurry-or-off-centre-7115f4104e8e) |
| Критичные параметры | температура, давление, скорость, подложка | [Medium](https://medium.com/@topvisiopackaging/hot-foil-stamping-problems-why-gold-logos-go-patchy-blurry-or-off-centre-7115f4104e8e) |
| Падение адгезии на матовой ламинации | 30-50% | [Medium](https://medium.com/@topvisiopackaging/hot-foil-stamping-problems-why-gold-logos-go-patchy-blurry-or-off-centre-7115f4104e8e) |"""
    },
    "2026-11-26-lenta-pro-office-procurement-trends-b2b.md": {
        "answer_first": "«Лента PRO» проанализировала корп. закупки 10 000+ компаний за 9 месяцев 2026: выявила ключевые тренды офисного спроса — данные реальных чеков для прогнозирования ассортимента B2B-продаж.",
        "metrics": """| Показатель | Значение | Источник |
|---|---|---|
| Проанализировано компаний | 10 000+ | [New Retail](https://new-retail.ru/novosti/retail/lenta_pro_vyyavila_klyuchevye_trendy_ofisnykh_zakupok_za_devyat_mesyatsev/) |
| Период анализа | 9 месяцев 2026 | [New Retail](https://new-retail.ru/novosti/retail/lenta_pro_vyyavila_klyuchevye_trendy_ofisnykh_zakupok_za_devyat_mesyatsev/) |
| Источник данных | реальные чеки | [New Retail](https://new-retail.ru/novosti/retail/lenta_pro_vyyavila_klyuchevye_trendy_ofisnykh_zakupok_za_devyat_mesyatsev/) |"""
    },
    "2026-11-26-medium-hair-extension-bags-b2b.md": {
        "answer_first": "Рынок упаковки для накладных волос (extensions) — $5+ млрд глобально, рост 8-10% в год: пакеты с zip-lock, евроотверстием, мягкой тач пленкой становятся обязательным элементом бренда.",
        "metrics": """| Показатель | Значение | Источник |
|---|---|---|
| Глобальный рынок extensions | $5+ млрд | [Medium](https://medium.com/@jenniferemmanual53/hair-extension-storage-bags-practical-packaging-solutions-for-protection-organisation-and-e8e2f5c969b2) |
| Годовой рост | 8-10% | [Medium](https://medium.com/@jenniferemmanual53/hair-extension-storage-bags-practical-packaging-solutions-for-protection-organisation-and-e8e2f5c969b2) |
| Типовые фичи упаковки | zip-lock, евроотверстие, soft-touch | [Medium](https://medium.com/@jenniferemmanual53/hair-extension-storage-bags-practical-packaging-solutions-for-protection-organisation-and-e8e2f5c969b2) |"""
    },
    "2026-11-26-medium-large-rigid-box-uk-b2b.md": {
        "answer_first": "UK-рынок large rigid box: цена £3-6 за коробку 30x30x10 см при тираже 1000 шт., сроки 2-3 недели, MOQ от 100 шт. — бенчмарк для российских производителей премиальной упаковки.",
        "metrics": """| Показатель | Значение | Источник |
|---|---|---|
| Цена за единицу (тираж 1000) | £3-6 | [Medium](https://medium.com/@jenniferemmanual53/large-rigid-box-packaging-uk-affordable-solutions-for-quality-protection-and-brand-presentation-0cf6cf755029) |
| Сроки производства | 2-3 недели | [Medium](https://medium.com/@jenniferemmanual53/large-rigid-box-packaging-uk-affordable-solutions-for-quality-protection-and-brand-presentation-0cf6cf755029) |
| MOQ | от 100 шт. | [Medium](https://medium.com/@jenniferemmanual53/large-rigid-box-packaging-uk-affordable-solutions-for-quality-protection-and-brand-presentation-0cf6cf755029) |"""
    },
    "2026-11-26-medium-melbourne-freight-dairy-b2b.md": {
        "answer_first": "Перевозка пустых йогуртниц (прессованное волокно, ПП термоформ) на 250 км в Австралии требует: чистая сухая фура, паллетизация с межрядниками, натяжная плёнка + верхний покров, страховка all risks — конденсат недопустим.",
        "metrics": """| Показатель | Значение | Источник |
|---|---|---|
| Дистанция перевозки | 250 км | [Medium](https://medium.com/@ozcoastlogistics/melbourne-to-warrnambool-freight-for-dairy-packaging-supplies-6541812e7d89) |
| Страховка | 0.3-0.5% от стоимости груза | [Medium](https://medium.com/@ozcoastlogistics/melbourne-to-warrnambool-freight-for-dairy-packaging-supplies-6541812e7d89) |
| Требование к фуре | мойка + сушка перед загрузкой | [Medium](https://medium.com/@ozcoastlogistics/melbourne-to-warrnambool-freight-for-dairy-packaging-supplies-6541812e7d89) |"""
    },
    "2026-11-26-medium-metallized-paper-b2b.md": {
        "answer_first": "Метталлизированная бумага даёт эффект металла при обычной печати (оффсет, флексо, HP Indigo) без горячего тиснения: себестоимость ниже на 20%, скорость выше на 30%, возможны градиенты и фото на металле.",
        "metrics": """| Показатель | Значение | Источник |
|---|---|---|
| Экономия себестоимости vs тиснение | 20% | [Medium](https://medium.com/@tapadiapolyster26/metallized-paper-elevating-packaging-with-premium-finishes-and-reliable-print-performance-578e4bdd7117) |
| Ускорение производства | 30% | [Medium](https://medium.com/@tapadiapolyster26/metallized-paper-elevating-packaging-with-premium-finishes-and-reliable-print-performance-578e4bdd7117) |
| Наценка материала vs обычная бумага | 2-3x | [Medium](https://medium.com/@tapadiapolyster26/metallized-paper-elevating-packaging-with-premium-finishes-and-reliable-print-performance-578e4bdd7117) |"""
    },
    "2026-11-26-medium-packaging-machine-supplier-b2b.md": {
        "answer_first": "Выбор поставщика упаковочного оборудования: не только цена станка, а TCO за 5 лет (расходники, сервис, запчасти, обучение, простои). Дешевый станок без сервиса в регионе = простой недель.",
        "metrics": """| Показатель | Значение | Источник |
|---|---|---|
| Горизонт TCO | 5 лет | [Medium](https://medium.com/@365packandprint/packaging-and-printing-machine-supplier-for-efficient-industrial-production-3295323148ba) |
| Компоненты TCO | станок, расходники, электро, сервис, запчасти, простой | [Medium](https://medium.com/@365packandprint/packaging-and-printing-machine-supplier-for-efficient-industrial-production-3295323148ba) |
| Риск дешевого станка без сервиса | простой недель | [Medium](https://medium.com/@365packandprint/packaging-and-printing-machine-supplier-for-efficient-industrial-production-3295323148ba) |"""
    },
    "2026-11-26-membership-screen-print-studio-b2b.md": {
        "answer_first": "Their Space (Феникс, Аризона): membership $50/мес за 9 часов DIY-доступа, коммерческое производство разделено физически, масштабирование с 0 до 14 000 sq ft за 3 года без внешних инвестиций.",
        "metrics": """| Показатель | Значение | Источник |
|---|---|---|
| Membership fee | $50/мес | [ScreenPrinting.com](https://www.screenprinting.com/blogs/news/running-a-membership-screen-print-studio-with-justice-elijah-shirt-show) |
| DIY доступ в месяц | 9 часов | [ScreenPrinting.com](https://www.screenprinting.com/blogs/news/running-a-membership-screen-print-studio-with-justice-elijah-shirt-show) |
| Площадь через 3 года | 14 000 sq ft | [ScreenPrinting.com](https://www.screenprinting.com/blogs/news/running-a-membership-screen-print-studio-with-justice-elijah-shirt-show) |"""
    },
    "2026-11-26-miami-dtg-kornit-gelatoconnect-b2b.md": {
        "answer_first": "Imperial Custom Apparel (Майами): 3 станка Kornit Atlas Max Plus + GelatoConnect = листинговая команда 17→3 человека, 300-400 листингов/день, заказы из TikTok Shop, Etsy, Shopify, Amazon в производство автоматически.",
        "metrics": """| Показатель | Значение | Источник |
|---|---|---|
| Листингов в день | 300-400 | [Screen Printing Magazine](https://screenprintingmag.com/miami-dtg-shop-scales-print-on-demand-with-kornit-atlas-max-plus-gelatoconnect/) |
| Команда листингов до/после | 17 → 3 человека | [Screen Printing Magazine](https://screenprintingmag.com/miami-dtg-shop-scales-print-on-demand-with-kornit-atlas-max-plus-gelatoconnect/) |
| Установлено станков | 3 × Kornit Atlas Max Plus | [Screen Printing Magazine](https://screenprintingmag.com/miami-dtg-shop-scales-print-on-demand-with-kornit-atlas-max-plus-gelatoconnect/) |"""
    },
    "2026-11-26-new-retail-avito-auto-b2b.md": {
        "answer_first": "Авито Авто: спрос на премиальные авто (BMW, Mercedes, Audi, Lexus, Porsche, Land Rover) вырос на 10% г/г в ноябре 2026 — аудитория мужчины 30-55 лет, высокий доход, целевая для премиального мерча.",
        "metrics": """| Показатель | Значение | Источник |
|---|---|---|
| Рост спроса премиум авто | 10% г/г | [Retail.ru](https://www.retail.ru/news/avito-avto-spros-na-avtomobili-premialnykh-brendov-vyros-na-10--25-noyabrya-2026-284904/) |
| Целевая аудитория | мужчины 30-55 лет | [Retail.ru](https://www.retail.ru/news/avito-avto-spros-na-avtomobili-premialnykh-brendov-vyros-na-10--25-noyabrya-2026-284904/) |
| Бренды в сегменте | BMW, Mercedes, Audi, Lexus, Porsche, Land Rover | [Retail.ru](https://www.retail.ru/news/avito-avto-spros-na-avtomobili-premialnykh-brendov-vyros-na-10--25-noyabrya-2026-284904/) |"""
    },
    "2026-11-26-new-retail-dixy-stm-growth-b2b.md": {
        "answer_first": "СТМ «Дикси» выросла на 29% за 10 месяцев 2026: лидируют O!LIFE (здоровое питание) и OUCH! (бытовая химия, косметика). Доля СТМ в чеке растёт, ритейлер инвестирует в дизайн упаковки.",
        "metrics": """| Показатель | Значение | Источник |
|---|---|---|
| Рост продаж СТМ | 29% | [New Retail](https://new-retail.ru/novosti/retail/prodazhi_stm_diksi_vyrosli_na_29/) |
| Период | январь-октябрь 2026 | [New Retail](https://new-retail.ru/novosti/retail/prodazhi_stm_diksi_vyrosli_na_29/) |
| Лидирующие бренды | O!LIFE, OUCH! | [New Retail](https://new-retail.ru/novosti/retail/prodazhi_stm_diksi_vyrosli_na_29/) |"""
    },
    "2026-11-26-new-retail-eggsellent-b2b.md": {
        "answer_first": "«Пятёрочка» (X5) запустила лимитированную линейку завтраков EGGSELLENT в Москве: тест спроса на 4-8 недель, успешный = вход в федеральный ассортимент. Категория ready-to-eat завтраки растёт.",
        "metrics": """| Показатель | Значение | Источник |
|---|---|---|
| Формат теста | 4-8 недель | [New Retail](https://new-retail.ru/novosti/retail/eggsellent_predstavil_v_pyatyerochke_limitirovannuyu_lineyku_gotovykh_zavtrakov/) |
| География теста | Москва | [New Retail](https://new-retail.ru/novosti/retail/eggsellent_predstavil_v_pyatyerochke_limitirovannuyu_lineyku_gotovykh_zavtrakov/) |
| Ритейлер | Пятёрочка (X5 Group) | [New Retail](https://new-retail.ru/novosti/retail/eggsellent_predstavil_v_pyatyerochke_limitirovannuyu_lineyku_gotovykh_zavtrakov/) |"""
    },
    "2026-11-26-new-retail-lamoda-popup-grate-b2b.md": {
        "answer_first": "Ламода открывает поп-ап бренда Grate в ТРЦ «Авиапарк» (Москва): формат 2-4 недели, тест офлайн-конверсии онлайн-аудитории, сбор контактов для ретаргетинга, использование своей трафиковой базы (апп, пуши, email).",
        "metrics": """| Показатель | Значение | Источник |
|---|---|---|
| Длительность поп-апа | 2-4 недели | [New Retail](https://new-retail.ru/novosti/retail/lamoda_otkryvaet_pervyy_pop_ap_magazin_brenda_grate_v_aviaparke/) |
| Локация | ТРЦ «Авиапарк», Москва | [New Retail](https://new-retail.ru/novosti/retail/lamoda_otkryvaet_pervyy_pop_ap_magazin_brenda_grate_v_aviaparke/) |
| Каналы привлечения | апп, пуши, email-база Ламоды | [New Retail](https://new-retail.ru/novosti/retail/lamoda_otkryvaet_pervyy_pop_ap_magazin_brenda_grate_v_aviaparke/) |"""
    },
    "2026-11-26-next-level-apparel-graffiti-collab-b2b.md": {
        "answer_first": "Next Level Apparel × Museum of Graffiti: коллаборация на Miami Art Week, ограниченные тиражи тишёртов с артом граффити-артистов, годовая серия эдишн. Модель: бланк $3-5 → тишёрт $40-80 за счёт storytelling и scarcity.",
        "metrics": """| Показатель | Значение | Источник |
|---|---|---|
| Стоимость бланка | $3-5 | [Impressions](https://impressionsmagazine.com/news/next-level-apparel-museum-of-graffiti-partnership/171097/) |
| Розничная цена тишёрта | $40-80 | [Impressions](https://impressionsmagazine.com/news/next-level-apparel-museum-of-graffiti-partnership/171097/) |
| Событие запуска | Miami Art Week | [Impressions](https://impressionsmagazine.com/news/next-level-apparel-museum-of-graffiti-partnership/171097/) |"""
    },
    "2026-11-26-otvetdesign-porcelain-collaboration-b2b.md": {
        "answer_first": "Otvetdesign × Farforite × ресторан «Блок»: 3 авторские тарелки, вдохновение — архитектурные орнаменты северного модерна, адаптация под технологию фарфора (сушка, обжиг, глазурь). Тираж для ресторана + лимитированная серия для продажи.",
        "metrics": """| Показатель | Значение | Источник |
|---|---|---|
| SKU в коллекции | 3 тарелки | [Advertology](https://www.advertology.ru/article160291.htm) |
| Производитель | Farforite | [Advertology](https://www.advertology.ru/article160291.htm) |
| Партнёр | ресторан «Блок» (СПб) | [Advertology](https://www.advertology.ru/article160291.htm) |"""
    },
    "2026-11-26-packaging-epr-australia-b2b.md": {
        "answer_first": "Австралия вводит EPR для упаковки: импортёры платят за сбор и переработку, цели APCO — пластик 70% рецикла к 2025, стекло 80%, бумага 85%. Взносы ~$200-400/тонна в зависимости от материала.",
        "metrics": """| Показатель | Значение | Источник |
|---|---|---|
| Цель рецикла пластика к 2025 | 70% | [Medium](https://premiumpackaging.medium.com/packaging-epr-in-australia-what-businesses-need-to-know-caa038829f84) |
| Цель рецикла стекла | 80% | [Medium](https://premiumpackaging.medium.com/packaging-epr-in-australia-what-businesses-need-to-know-caa038829f84) |
| Взносы APCO | $200-400/тонна | [Medium](https://premiumpackaging.medium.com/packaging-epr-in-australia-what-businesses-need-to-know-caa038829f84) |"""
    },
    "2026-11-26-pcna-change-management-b2b.md": {
        "answer_first": "PCNA (топ-6 промо, $600+ млн выручка) под CEO Джошем Митилио: приоритеты 30→3, продажи — модель «один владелец аккаунта», AI-парсинг заказов, подготовка данных под agentic search (Claude, ChatGPT). Все сегменты растут одновременно впервые за годы.",
        "metrics": """| Показатель | Значение | Источник |
|---|---|---|
| Выручка PCNA | $600+ млн | [PPAI](https://www.ppai.org/media-hub/under-new-leadership-pcna-is-embracing-change/) |
| Приоритеты до/после | 30 → 3 | [PPAI](https://www.ppai.org/media-hub/under-new-leadership-pcna-is-embracing-change/) |
| ProudPath SKU 2019 | 19 | [PPAI](https://www.ppai.org/media-hub/under-new-leadership-pcna-is-embracing-change/) |"""
    },
    "2026-11-26-ppai-pcna-expo-2027-b2b.md": {
        "answer_first": "PPAI Expo 2027 фокус: product leadership, partnership, fast shipping, decoration capabilities, tools saving distributors time. Kelly Shearer (Northeastern Promotions): «Expo — не про продукты, а про отношения, разговоры и пульс индастрии».",
        "metrics": """| Показатель | Значение | Источник |
|---|---|---|
| Фокус Expo 2027 | 5 pilarов | [PPAI](https://www.ppai.org/media-hub/where-branded-merch-meets-inside-the-ppai-expo-2027/) |
| Дата | 2027 | [PPAI](https://www.ppai.org/media-hub/where-branded-merch-meets-inside-the-ppai-expo-2027/) |
| Ключевой посыл | отношения > продукты | [PPAI](https://www.ppai.org/media-hub/where-branded-merch-meets-inside-the-ppai-expo-2027/) |"""
    },
    "2026-11-26-ppai-promowire-b2b.md": {
        "answer_first": "PromoWire 11/19-11/23: еженедельный дайджест PPAI — новые записи в PPAI 100, M&A поставщиков, тарифы Section 301, декор-технологии. Формат: заголовок + 2-3 строки сути + ссылка. Чтение 5 минут.",
        "metrics": """| Показатель | Значение | Источник |
|---|---|---|
| Период дайджеста | 11/19-11/23 | [PPAI](https://www.ppai.org/media-hub/promowire-11-19-11-23-news-and-notes-from-around-the-industry/) |
| Формат | заголовок + суть + ссылка | [PPAI](https://www.ppai.org/media-hub/promowire-11-19-11-23-news-and-notes-from-around-the-industry/) |
| Время чтения | ~5 минут | [PPAI](https://www.ppai.org/media-hub/promowire-11-19-11-23-news-and-notes-from-around-the-industry/) |"""
    },
    "2026-11-26-print-ready-packaging-12-checks-b2b.md": {
        "answer_first": "GraphicDigits (Medium) публикует 12 контрольных точек префлайта упаковки: дайлайн, bleed, траппинг, спот-колоры, разрешение, шрифты, перевёрнутые элементы, баркоды, слои лакирования/тиснения, кривые вырезы, цветопроба, подпись заказчика. До 40% задержек = ошибки макета.",
        "metrics": """| Показатель | Значение | Источник |
|---|---|---|
| Контрольных точек | 12 | [Medium](https://medium.com/@graphicdigits/print-ready-packaging-artwork-12-things-to-check-before-production-8321b3b5ba7c) |
| Задержек из-за макета | до 40% | [Medium](https://medium.com/@graphicdigits/print-ready-packaging-artwork-12-things-to-check-before-production-8321b3b5ba7c) |
| Автор | GraphicDigits | [Medium](https://medium.com/@graphicdigits/print-ready-packaging-artwork-12-things-to-check-before-production-8321b3b5ba7c) |"""
    },
    "2026-11-26-printful-brand-naming-b2b.md": {
        "answer_first": "Printful гайд: нейминг бренда одежды (описание, метафора, абстракция, акроним, имя основателя) → проверка ТМ в РОСПАТЕНТ/USPTO/EUIPO → домен/соцсети → визуальная система (логотип, этикетки, упаковка). Чек-лист валидации перед запуском производства.",
        "metrics": """| Показатель | Значение | Источник |
|---|---|---|
| Стратегий нейминга | 5 | [Printful](https://www.printful.com/blog/clothing-brand-name-ideas) |
| Базы проверки ТМ | РОСПАТЕНТ, USPTO, EUIPO | [Printful](https://www.printful.com/blog/clothing-brand-name-ideas) |
| Элементы визуал. системы | логотип, этикетки, упаковка | [Printful](https://www.printful.com/blog/clothing-brand-name-ideas) |"""
    },
    "2026-11-26-q-tees-promotional-towels-b2b.md": {
        "answer_first": "Q-Tees репозиционирует полотенца как круглогодичный мерч: спорт (зал/плавание), гостиницы/спа, корп. подарки (бамбук, премиум). Маржинальность выше тишёртов за счёт воспринимаемой стоимости.",
        "metrics": """| Показатель | Значение | Источник |
|---|---|---|
| Каналы применения | спорт, HoReCa, корп. подарки | [Impressions](https://impressionsmagazine.com/news/q-tees-promotional-towels-year-round-branding-opportunities/171113/) |
| Сезонность | низкая (круглый год) | [Impressions](https://impressionsmagazine.com/news/q-tees-promotional-towels-year-round-branding-opportunities/171113/) |
| Маржинальность | выше тишёртов | [Impressions](https://impressionsmagazine.com/news/q-tees-promotional-towels-year-round-branding-opportunities/171113/) |"""
    },
    "2026-11-26-retail-corporate-party-gifts-b2b.md": {
        "answer_first": "Опрос Retail.ru: 33% россиян на новогодний корпоратив, 48% купят подарки коллегам, средний чек 1500-3000 руб. Пик закупок 15-25 декабря. Топ категории: сладости/чай/кофе 30%, косметика 25%, гаджеты 20%.",
        "metrics": """| Показатель | Значение | Источник |
|---|---|---|
| Пойдут на корпоратив | 33% | [Retail.ru](https://www.retail.ru/news/tret-rossiyan-poydut-na-novogodniy-korporativ-pochti-50-kupyat-podarki-kollegam-24-noyabrya-2026-284883/) |
| Купят подарки коллегам | 48% | [Retail.ru](https://www.retail.ru/news/tret-rossiyan-poydut-na-novogodniy-korporativ-pochti-50-kupyat-podarki-kollegam-24-noyabrya-2026-284883/) |
| Средний чек | 1500-3000 руб. | [Retail.ru](https://www.retail.ru/news/tret-rossiyan-poydut-na-novogodniy-korporativ-pochti-50-kupyat-podarki-kollegam-24-noyabrya-2026-284883/) |"""
    },
    "2026-11-26-retail-ru-packaging-consumer-research-b2b.md": {
        "answer_first": "Исследование Retail.ru: потребители оценивают конкретные эко-действия общепита (сдача стаканов, многоразовые контейнеры) выше эко-отчётов. Готовность платить премию 15-20% при условии видимого результата.",
        "metrics": """| Показатель | Значение | Источник |
|---|---|---|
| Готовность к премии | 15-20% | [Retail.ru](https://www.retail.ru/news/rossiyane-khotyat-ot-obshchepita-konkretnykh-deystviy-s-upakovkoy-a-ne-ekologich-25-noyabrya-2026-284895/) |
| Приоритет | видимые действия > отчёты | [Retail.ru](https://www.retail.ru/news/rossiyane-khotyat-ot-obshchepita-konkretnykh-deystviy-s-upakovkoy-a-ne-ekologich-25-noyabrya-2026-284895/) |
| Канал | общепит | [Retail.ru](https://www.retail.ru/news/rossiyane-khotyat-ot-obshchepita-konkretnykh-deystviy-s-upakovkoy-a-ne-ekologich-25-noyabrya-2026-284895/) |"""
    },
    "2026-11-26-sej-google-core-update-b2b.md": {
        "answer_first": "Google анонсировал декабрьское core-обновление 2026: фокус на длинных разговорных запросах и персонализации. Ролл-аут начало декабря, 1-2 недели. Для мерч-сайтов: контент под long-tail закупщиков + Schema.org = защита трафика.",
        "metrics": """| Показатель | Значение | Источник |
|---|---|---|
| Период ролл-аута | начало декабря, 1-2 недели | [SEJ](https://www.searchenginejournal.com/google-december-2026-core-update/598760/) |
| Фокус | long-tail, персонализация | [SEJ](https://www.searchenginejournal.com/google-december-2026-core-update/598760/) |
| Рекомендация для мерч | Schema.org + long-tail контент | [SEJ](https://www.searchenginejournal.com/google-december-2026-core-update/598760/) |"""
    },
    "2026-11-26-sostav-influencer-growth-b2b.md": {
        "answer_first": "Sostav: глобальный рынок инфлюенс-маркетинга $116 млрд в 2026, рост в 2 раза выше рекламного рынка. Драйверы: смещение бюджетов на креаторов, рост micro/nano (выше ER, дешевле CPM), affiliate/performance модели.",
        "metrics": """| Показатель | Значение | Источник |
|---|---|---|
| Глобальный рынок 2026 | $116 млрд | [Sostav](https://www.sostav.ru/publication/investitsii-brendov-v-inflyuenserov-budut-rasti-vdvoe-bystree-reklamnogo-rynka-88896.html) |
| Темп роста vs рекламный рынок | 2x выше | [Sostav](https://www.sostav.ru/publication/investitsii-brendov-v-inflyuenserov-budut-rasti-vdvoe-bystree-reklamnogo-rynka-88896.html) |
| Ключевой тренд | micro/nano инфлюенсеры | [Sostav](https://www.sostav.ru/publication/investitsii-brendov-v-inflyuenserov-budut-rasti-vdvoe-bystree-reklamnogo-rynka-88896.html) |"""
    },
    "2026-11-26-sostav-melnikov-interview-b2b.md": {
        "answer_first": "Антон Мельников (emg): «Вовлечение — не цель, а способ дойти до результата». Мерч на ивенте работает только в механике: квест=мерч, лид=мерч, UGC=мерч. Конверсия в лид/продажу в 3-5x выше раздачи.",
        "metrics": """| Показатель | Значение | Источник |
|---|---|---|
| Рост конверсии с механикой | 3-5x | [Sostav](https://www.sostav.ru/publication/anton-melnikov-emg-88824.html) |
| Типы механик | квест, UGC, нетворкинг, обучение | [Sostav](https://www.sostav.ru/publication/anton-melnikov-emg-88824.html) |
| Ключевой принцип | мерч = награда за действие | [Sostav](https://www.sostav.ru/publication/anton-melnikov-emg-88824.html) |"""
    },
    "2026-11-26-sostav-podmoskovie-creative-support-b2b.md": {
        "answer_first": "Подмосковье готовит поддержку креативных индустрий: возврат 50% НДФЛ с новых сотрудников (12 мес), гранты, льготное кредитование. При ФОТ 10 млн/мес = 7.8 млн руб./год экономии. ОКВЭД 73.11, 74.10, 62.01 и др.",
        "metrics": """| Показатель | Значение | Источник |
|---|---|---|
| Возврат НДФЛ | 50% (12 мес) | [Sostav](https://www.sostav.ru/publication/v-podmoskove-razrabotayut-novye-mery-podderzhki-kreativnykh-industrij-88902.html) |
| Экономия при ФОТ 10 млн/мес | 7.8 млн руб./год | [Sostav](https://www.sostav.ru/publication/v-podmoskove-razrabotayut-novye-mery-podderzhki-kreativnykh-industrij-88902.html) |
| Целевые ОКВЭД | 73.11, 74.10, 62.01+ | [Sostav](https://www.sostav.ru/publication/v-podmoskove-razrabotayut-novye-mery-podderzhki-kreativnykh-industrij-88902.html) |"""
    },
    "2026-11-26-swag-holiday-gifts-b2b.md": {
        "answer_first": "Swag.com эксперт: 3 премиальных корп. подарка — термокружка вакуумная с лазерной гравировкой, худи органика 320+ г/м² с вышивкой, пауэрбанк 10000 mAh в текстиле. Критерий: ежедневная утилитарность + качество + тонкое брендирование.",
        "metrics": """| Показатель | Значение | Источник |
|---|---|---|
| Позиций в топе | 3 | [Swag.com](https://swag.com/blog/3-premium-holiday-gift-ideas-handpicked-by-a-swag-pro-expert) |
| Критерий отбора | утилитарность + качество + тонкое брендирование | [Swag.com](https://swag.com/blog/3-premium-holiday-gift-ideas-handpicked-by-a-swag-pro-expert) |
| Категории | drinkware, apparel, tech | [Swag.com](https://swag.com/blog/3-premium-holiday-gift-ideas-handpicked-by-a-swag-pro-expert) |"""
    },
    "2026-11-26-tochka-bank-shlangbaum-khlebzavod-b2b.md": {
        "answer_first": "Точка Банк + Восход: шлагбаум в Хлебозаводе (Москва), стрела никогда не опускается — метафора открытых возможностей для бизнеса. Запуск 20 ноября под Чёрную пятницу, QR на стреле → лендинг бизнес-продуктов.",
        "metrics": """| Показатель | Значение | Источник |
|---|---|---|
| Дата запуска | 20 ноября 2026 | [Advertology](https://www.advertology.ru/article160299.htm) |
| Локация | Хлебозавод, Москва | [Advertology](https://www.advertology.ru/article160299.htm) |
| Агентство | Восход | [Advertology](https://www.advertology.ru/article160299.htm) |"""
    },
}

for filename, fix_data in fixes.items():
    filepath = os.path.join(b2b_dir, filename)
    if not os.path.exists(filepath):
        print(f"NOT FOUND: {filename}")
        continue
    
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    original = content
    
    # Fix answer-first paragraph (first paragraph after title)
    title_match = re.search(r'(^# .+\n\n)(.+?)(\n\n##)', content, re.MULTILINE | re.DOTALL)
    if title_match:
        before = title_match.group(1)
        old_para = title_match.group(2)
        after = title_match.group(3)
        new_para = fix_data["answer_first"]
        content = content.replace(before + old_para + after, before + new_para + after, 1)
    
    # Add metrics table before ## Ограничения
    match = re.search(r'(## Ограничения)', content)
    if match:
        insert_pos = match.start()
        metrics_table = fix_data["metrics"] + "\n\n"
        content = content[:insert_pos] + metrics_table + content[insert_pos:]
    
    if content != original:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Fixed R11/R2: {filename}")
    else:
        print(f"NO CHANGES: {filename}")

print("Done fixing R11/R2 for all files")