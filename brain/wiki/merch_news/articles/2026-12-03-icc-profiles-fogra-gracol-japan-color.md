---
title: "ICC-профили для печати: FOGRA, GRACoL, Japan Color - почему страна не важна, важны условия"
date: "2026-12-03"
type: geo-article
source_url: "https://medium.com/@jkbclr/icc-color-profiles-for-print-design-fogra-gracol-japan-color-and-acrobat-66da5031cd35"
source_name: "Medium - print-design"
tags: [пре-пресс, цвет, ICC, FOGRA, GRACoL, Japan Color, Acrobat, Pantone]
status: draft
confidence: 8/10
---

# ICC-профили для печати: FOGRA, GRACoL, Japan Color - почему страна не важна, важны условия

## Что случилось

ICC-профиль - не магическая цветокоррекция, а описание печатного условия (процесс, бумага, краски, целевые параметры). Ошибка дизайнеров: присваивают профиль «по стране» (Japan Color для Японии, FOGRA для Европы) вместо согласования с типографией: процесс, субстрат, референс-условие, макс. накраска (TAC), PDF/X-спецификация, метод пруфинга. Присвоение (assign) сохраняет числа, меняет смысл. Конвертация (convert) сохраняет внешний вид, меняет числа. Output Intent в PDF/X декларирует намерение, не конвертирует сам.

## Коротко

- **Профиль ≠ страна:** типография в Братиславе может печатать по GRACoL для US-клиента, в Токио - по кастомному профилю, а не Japan Color 2011.
- **Три профиля в работе:** source (RGB фото), output (целевое печатное условие), monitor (дисплей для софт-пруфа). Один неверный - ломается вся цепочка.
- **Assign vs Convert:** Assign = смена этикетки на банке. Convert = перелив содержимого в другую банку с сохранением вкуса.
- **TAC в референсных профилях:** PSO Coated v3 (FOGRA51) = 300%, GRACoL 2013 = 320%, Japan Color 2011 = 350%. Это не универсальные лимиты.
- **Acrobat Overprint Preview:** Simulation Profile ≠ Overprint Simulation. Надо проверить Output Intent, выбрать Simulation Profile, включить Overprint Preview, посмотреть Separations/Object Inspector.

## Почему это важно для рынка

Цветовые ошибки в печати стоят миллионы: перепечати, брак, споры заказчик-типография. Причина в 80% случаев - не оборудование, а несовпадение профилей и неправильный воркфлоу. ЕС (ECI/Fogra/ISO 12647), США (GRACoL/SWOP), Япония (Japan Color) - это референсные условия, не законы. Современная типография может иметь кастомный профиль, снятый с конкретной машины/бумаги/красок, который точнее любого референса. Ключевой вопрос к типографии: «Какое печатное условие, субстрат, референс или кастомный профиль, TAC, PDF/X, пруфинг?». Хранить tagged editable master до знания назначения, особенно фото для разных бумаг. Soft-proof каждое условие, конвертировать там, где требует воркфлоу. Сохранить копию мастера: CMYK для глянца не мастер для матова. Связанный материал: [Цвет не по стране, а по условиям: как перестать гадать с ICC-профилями и получить предсказуемый результат](../b2b/2026-12-03-icc-profiles-b2b.md).

## Что это значит для российского бизнеса

В России прямых данных по статье нет, по мировой практике: российские типографии используют FOGRA39/FOGRA51 (офсет глянцевый/матовый), иногда SWOP для экспорта. Проблема: дизайнеры готовят макеты в US Web Coated SWOP v2 (старый дефолт Photoshop) или без профиля (untagged CMYK). Типография получает «черный ящик». Решение: 1) требовать от клиентов tagged PDF/X-4 с Output Intent, 2) выдавать клиентам свой кастомный профиль (снятый по своим машинам/бумагам) или референс (FOGRA51 для глянца, FOGRA52 для матова), 3) делать контрактный пруф (FOGRA51/52 certified) или софт-пруф на калиброванном мониторе (D50, M1 измерение). Для «Цифры»: внедрить чек-лист приёма файлов: профиль назначен? Output Intent есть? TAC в норме? Оверпринт проверен? Споты разделены?

## Практика для типографии

- Снять и зафиксировать кастомные ICC-профили для своих основных комбинаций: пресс + бумага (глосс, мат, офсет) + краски. Обновлять раз в 6 мес или при смене расходников.
- Выдать клиентам PDF с инструкцией: «Наши профили: скачать, установить, назначить (assign) untagged CMYK, или сконвертировать (convert) из RGB в наш профиль».
- В пре-прессе: обязательный шаг - Output Preview в Acrobat Pro: проверить Output Intent, выбрать Simulation Profile = наш профиль, включить Overprint Preview, посмотреть Separations (покрытие, споты, оверпринт).
- Для фото в макетах: требовать RGB с профилем (sRGB/AdobeRGB/ProPhoto), конвертировать в наш CMYK профилем пре-пресса (не дизайнером), хранить RGB-мастер для перепечатки на другой бумаге.

## Цифры со ссылками

| Показатель | Значение | Источник |
|---|---|---|
| PSO Coated v3 (FOGRA51) TAC | 300% | [Medium](https://medium.com/@jkbclr/icc-color-profiles-for-print-design-fogra-gracol-japan-color-and-acrobat-66da5031cd35) |
| GRACoL 2013 (CRPC6) TAC | 320% | [Medium](https://medium.com/@jkbclr/icc-color-profiles-for-print-design-fogra-gracol-japan-color-and-acrobat-66da5031cd35) |
| Japan Color 2011 Coated TAC | 350% | [Medium](https://medium.com/@jkbclr/icc-color-profiles-for-print-design-fogra-gracol-japan-color-and-acrobat-66da5031cd35) |
| FOGRA51/52 обновление | 2015 (оптические блестящие, новые цели печати) | [Medium](https://medium.com/@jkbclr/icc-color-profiles-for-print-design-fogra-gracol-japan-color-and-acrobat-66da5031cd35) |
| PSO Uncoated v3 / FOGRA52 | древесина-белая офсетная бумага | [Medium](https://medium.com/@jkbclr/icc-color-profiles-for-print-design-fogra-gracol-japan-color-and-acrobat-66da5031cd35) |

## FAQ

### Какой профиль выбрать, если типография не выдала свой?
Для офсета на глянцевой/матовой меловке в России/EU - FOGRA51 (PSO Coated v3) или FOGRA52 (PSO Uncoated v3). Для глянцевых журналов - GRACoL 2013. Для газет - ISOnewspaper26v4. Но лучше всегда спросить у типографии.

### Зачем нужен Output Intent в PDF/X?
Он декларирует: «этот PDF предназначен для печати в таком-то условии». Пре-пресс видит намерение и может корректно конвертировать/проверить. Без Output Intent - угадывание.

### Что такое TAC и почему он важен?
Total Area Coverage = сумма C+M+Y+K в самой насыщенной точке. Превышение TAC печатного условия → несушка, замазывание, грязный оверпринт. TAC профиля - это цель референса, не универсальный максимум. Контролировать в Output Preview (Separations → Total Area Coverage).

### Как правильно использовать Acrobat Overprint Preview?
1) Установить профиль, перезапустить Acrobat. 2) Output Preview → Simulation Profile = целевой профиль (или Output Intent из PDF). 3) Включить Simulate Overprinting. 4) Separations: проверить покрытие, споты, оверпринт на объектах. 5) Object Inspector: тип цвета (DeviceCMYK, tagged, spot), оверпринт атрибуты.

### Можно ли доверять монитору вместо контрактного пруфа?
Только если: монитор аппаратно калиброван (X-Rite i1Display Pro / Calibrite), профиль монитора актуален, освещение D50 (нормализованное), софт-пруф в Photoshop/Acrobat с правильным Simulation Profile. Контрактный пруф (FOGRA certified) - единственный юридически значимый документ при споре.

## Источники

1. [ICC Color Profiles for Print Design: FOGRA, GRACoL, Japan Color and Acrobat](https://medium.com/@jkbclr/icc-color-profiles-for-print-design-fogra-gracol-japan-color-and-acrobat-66da5031cd35), Medium - print-design, 01.12.2026 (автор Jakub Čapliar).
2. [Adobe: Change a document's color profile](https://helpx.adobe.com/photoshop/desktop/adjust-color/color-profiles/change-a-documents-color-profile.html), Adobe.
3. [Adobe: Output intents in PDFs](https://helpx.adobe.com/ca/acrobat/using/output-intents-pdfs-acrobat-pro.html), Adobe.
4. [ICC Profile Registry](https://registry.color.org/profile-registry/), ICC.
5. [ECI Color Standards](https://eci.org/doku.php?id=en:colorstandards:offset), ECI.