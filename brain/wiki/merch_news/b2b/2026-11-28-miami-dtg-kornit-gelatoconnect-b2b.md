---
title: "POD-производство на 400 SKU в день: как DTG + MES убирают ручную работу"
date: "2026-11-28"
type: b2b-news
source_url: "https://screenprintingmag.com/miami-dtg-shop-scales-print-on-demand-with-kornit-atlas-max-plus-gelatoconnect/"
source_name: "Screen Printing Magazine"
tags: [поди, dtg, автоматизация, маркетплейсы, закупка-оборудования]
status: draft
confidence: 8/10
---

# POD-производство на 400 SKU в день: как DTG + MES убирают ручную работа

**Miami-типография Imperial Custom Apparel сократила листинг-команду с 17 до 3 человек и вывела 300-400 листингов в сутки, установив три станка Kornit Atlas Max Plus и подключив GelatoConnect.**

## Контекст

Проблема POD: заказы с маркетплейсов обрабатываются вручную. Imperial Custom Apparel решил это: 3 станка Kornit Atlas Max Plus + GelatoConnect. Результат: листинг-команда 17 → 3 человека, 300-400 SKU в сутки [Screen Printing Magazine](https://screenprintingmag.com/miami-dtg-shop-scales-print-on-demand-with-kornit-atlas-max-plus-gelatoconnect/). Тренд: операторы 10-50 млн $ выручки ищут связку DTG/DTF + MES.

## Что с этим делать российскому бизнесу

1. **Проверить текущий парк DTG/DTF на совместимость с MES**: запросить у поставщика (GelatoConnect, Printful API, CustomCat, Printify) список поддерживаемых моделей. Если принтер в списке: запустить пилот на 1 линии за 2 недели.
2. **Рассчитать точку безубыточности автоматизации листингов**: при ручной стоимости $0.50-1.00 за листинг команда из 3-5 человек съедает $15-30k/мес. Автоматизация через MES окупается за 3-6 месяцев при объёме от 50 заказов/день.
3. **Подготовить файлы под industrial DTG стандарты**: PNG 300 dpi, sRGB, белый слой отдельным каналом. Это ускорит онбординг любого нового станка (Kornit, Epson, Ricoh, Brother) с недель до дней.
4. **Инициировать интеграцию с российскими маркетплейсами**: Ozon, Wildberries, Яндекс Маркет не имеют готовых коннекторов в GelatoConnect. Назначить backend-инженера на 2-4 недели для разработки шлюза: заказ из API маркетплейса → GelatoConnect → очередь печати.
5. **Включить в ТЗ закупки оборудования требование «MES-ready»**: открытый API, поддержка JDF/JMF, вебхуки статусов печати. Это избавит от вендор-лока при смене поставщика софта.

## Ограничения

- **Стоимость входа:** Kornit Atlas Max Plus: от ~$250k за станок, GelatoConnect: от €500/мес. Для малых объёмов (<30 заказов/день) дешевле аутсорсить печать к крупному POD-оператору.
- **Российские маркетплейсы вне коробки:** готовых коннекторов к Ozon/WB API в GelatoConnect нет: нужна кастомная разработка и согласование с безопасностью маркетплейса.

---

## Связанные материалы

- [Ребрендинг как операционная система: кейс Mark Formelle для 300+ магазинов и маркетплейсов](2026-11-28-mark-formelle-ony-rebrand-b2b.md): как ребрендинг становится дизайн-системой для масштабирования.

Источник: [Screen Printing Magazine](https://screenprintingmag.com/miami-dtg-shop-scales-print-on-demand-with-kornit-atlas-max-plus-gelatoconnect/), 2026-11-25.
Подготовлено: ЦИФРА18, 2026-11-28.