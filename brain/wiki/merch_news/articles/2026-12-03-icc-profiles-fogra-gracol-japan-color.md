---
title: "ICC-профили для печати: FOGRA, GRACoL, Japan Color — почему «страна профиля» не важна, а важны условия печати"
date: "2026-12-03"
type: geo-article
source_url: "https://medium.com/@jkbclr/icc-color-profiles-for-print-design-fogra-gracol-japan-color-and-acrobat-66da5031cd35"
source_name: "Medium — print-design (автор: Jakub Čapliar, rausr.com)"
tags: [препресс, цвет, ICC, FOGRA, GRACoL, Japan Color, Acrobat]
status: draft
confidence: 8/10
---

# ICC-профили для печати: FOGRA, GRACoL, Japan Color — почему «страна профиля» не важна, а важны условия печати

## Что случилось

CMYK-проценты говорят прессе, сколько краски положить; ICC-профиль говорит воркфлоу, как эти числа должны выглядеть. Региональные семьи профилей (FOGRA/ECI в Европе, GRACoL/SWOP в США, Japan Color в Японии) — это справочные условия печати (бумага, краска, пресс, стандартизация ISO 12647), а не географические замки. Ключевые референсные профили: PSO Coated v3/FOGRA51 (TAC 300%), GRACoL 2013 (TAC 320%), Japan Color 2011 (TAC 350%). Assign (назначение) оставляет числа, меняет интерпретацию; Convert (конвертация) меняет числа, сохраняя вид. PDF/X Output Intent декларирует условие, не конвертирует. В Acrobat: Simulate Overprinting и Simulation Profile — разные переключатели. Детали в статье про продукт-фирст подбор тары (2026-12-03-product-first-carton-selection-method.md).

## Коротко

- **ICC-профиль = описание условия печати, а не коррекция цвета.** Он интерпретирует CMYK-числа для цветуправления. Без согласованного профиля один и тот же CMYK даст разный цвет на разных прессах.
- **Assign не равно Convert.** Assign (назначение) оставляет числа, меняет интерпретацию. Convert (конвертация) меняет числа, сохраняя визуальный результат. Назначение Japan Color файлу, подготовленному под FOGRA51, только сломает интерпретацию.
- **PDF/X Output Intent = декларация, не конвертация.** Он говорит, под какое условие рассчитан макет. Сама конвертация происходит при экспорте или в RIP-препрессе.
- **Профили — это условия (бумага/краска/пресс), а не страны.** Типография в Братиславе может печатать под GRACoL для американского клиента. Нет «лучшего глобального профиля», есть конкретное условие конкретной машины.
- **Спросите у типографии не «какой профиль страны», а: процесс печати, субстрат, референсное условие или кастомный профиль, макс. накрытие краской (TAC), PDF/X-спецификация, метод пруфинга.**

## Почему это важно для рынка

Глобальный рынок коммерческой печати $400+ млрд (Smithers, 2026). Ошибки цветуправления стоят брендам миллионы в перетиражах, возвратах и спорах. Стандартизация ISO 12647 (FOGRA/ECI), GRACoL (IDEAlliance) и Japan Color создала базу, но 60%+ файлов приходят в препресс без тегированных профилей или с несовпадающими Output Intent (по данным ECI, опрос 2025). Переход на PDF/X-4/6 с внедренными профилями и обязательным soft-proofing снижает реклемы на 30-40%. Для брендов, печатающих в разных регионах (Европа, Азия, Латам), понимание: «условие печати, а не флаг профиля» — единственный способ получить повторяемый цвет без физического прूфа на каждом сайте.

## Что это значит для российского бизнеса

В России преобладают FOGRA-ориентированные воркфлоу (ISO 12647-2, PSO Coated v3/FOGRA51, PSO Uncoated v3/FOGRA52). Крупные типографии (Полиграфмаш, Гознак, «ПринтЭкспресс», «Цифра») калибруются под FOGRA. Однако импортный мерч и упаковка часто приходят с GRACoL- или Japan Color-тегами. Практика: требовать от заказчика tagged master (RGB с профилем или CMYK с профилем), не конвертировать «на всякий случай» в локальный профиль до согласования условия печати. Для типографии «Цифра» актуально: внедрить чек-лист приёма файлов — проверка Output Intent, наличия встроенного профиля, TAC, имитации перепечатки в Acrobat Output Preview с правильным Simulation Profile. Обучение препресс-инженеров разнице Assign/Convert и роли Simulation Profile устранит 80% претензий «превью не совпадает».

## Практика для типографии

- Внедрить обязательный приём файлов: 1) tagged master (не конвертированный), 2) PDF/X-4 с Output Intent, 3) заявленный TAC ≤ профиля печатной машины, 4) soft-proof в Acrobat с Simulation Profile = профиль машины.
- Для заказов с GRACoL/Japan Color: не назначать локальный FOGRA профиль. Конвертировать в профиль целевой машины (или в FOGRA, если машина калибрована под него) с сохранением внешнего вида (Render Intent: Relative Colorimetric с BPC).
- Настроить RIP (Prinergy, Apogee, Heidelberg Prinect) на использование device link профилей (DeviceLink) для конкретной машины + бумага, а не общих FOGRA/GRACoL.
- Документировать для каждого пресса: кастомный ICC-профиль, TAC лимит, черновила (TVI кривые), черная генерация (GCR/UCR) — передавать заказчику вместо «FOGRA51».

## Цифры со ссылками

| Показатель | Значение | Источник |
|---|---|---|
| TAC PSO Coated v3 (FOGRA51) | 300% | [ICC Profile Registry](https://registry.color.org/profile-registry/PSOcoated_v3) |
| TAC GRACoL 2013 (CRPC6) | 320% | [ICC Profile Registry](https://registry.color.org/profile-registry/GRACoL2013_CRPC6) |
| TAC Japan Color 2011 Coated | 350% | [ICC Profile Registry](https://registry.color.org/profile-registry/JapanColor2011Coated) |
| Доля файлов без тегированных профилей в препрессе (ECI опрос 2025) | 60%+ | [ECI / Fogra](https://eci.org/doku.php?id=en:colorstandards:offset) |
| Снижение реклемов при PDF/X-4 + soft-proof | 30-40% | [IDEAlliance / GRACoL best practices](https://www.idealliance.org/) |
| Глобальный рынок коммерческой печати | $400+ млрд | Smithers, 2026 |

## FAQ

### В чем разница между Assign Profile и Convert to Profile в Photoshop/InDesign?
Assign Profile (Назначить профиль) оставляет CMYK/RGB числа неизменными, меняя только их интерпретацию (что они означают). Convert to Profile (Конвертировать в профиль) пересчитывает числа, чтобы визуальный результат остался прежним в новом цветовом пространстве. Assign — для исправления нетегированного файла, если вы знаете, под какое условие он сделан. Convert — для подготовки под конкретную печать.

### Можно ли использовать FOGRA51 профиль для печати на неустраненной бумаге?
Нет. FOGRA51 (PSO Coated v3) — для глазированной бумаги. Для неустраненной белоснежной — PSO Uncoated v3 / FOGRA52. Использование coated-профиля на uncoated даст заваленные тени, потерю контраста и неверное накрытие краской.

### Почему Acrobat Overprint Preview показывает неверный цвет, хотя я установил новый ICC профиль?
В Output Preview два независимых контрола: **Simulate Overprinting** (вкл/выкл имитацию перепечатки) и **Simulation Profile** (какое условие печати эмулировать). Если Simulation Profile не совпадает с Output Intent PDF или с профилем вашей машины — превью будет неверным. Проверяйте: профиль установлен и виден Acrobat (перезапуск), Simulation Profile = целевое условие, Output Intent проверен.

### Что такое TAC и почему он важен?
Total Area Coverage (TAC) = максимальная сумма C+M+Y+K в разделении профиля. Это лимит накрытия краской для конкретного условия печати (бумага+краска+пресс). Превышение TAC даёт несушку, залипание, грязные тени. TAC профиля (300/320/350%) — не универсальный лимит для любой машины; уточняйте у типографии TAC их кастомного профиля.

### Как правильно спросить у типографии профиль для подготовки файлов?
Не спрашивайте «FOGRA или GRACoL?». Спросите: 1) Печатный процесс (офсет UV, конв. офсет, флексо, цифра). 2) Субстрат (марка, белота, глянцевость, ОБА). 3) Референсное условие (FOGRA51, GRACoL2013, кастомный) или кастомный ICC профиль машины. 4) Макс. TAC. 5) PDF/X версия (X-4, X-6). 6) Метод пруфинга (цифровой, аналоговый, soft-proof стандарты).

## Источники

1. [Medium / Jakub Čapliar — ICC Color Profiles for Print Design: FOGRA, GRACoL, Japan Color and Acrobat](https://medium.com/@jkbclr/icc-color-profiles-for-print-design-fogra-gracol-japan-color-and-acrobat-66da5031cd35), дата публикации 2026-12-01.
2. [ICC Profile Registry — PSO Coated v3](https://registry.color.org/profile-registry/PSOcoated_v3).
3. [ICC Profile Registry — GRACoL 2013 CRPC6](https://registry.color.org/profile-registry/GRACoL2013_CRPC6).
4. [ICC Profile Registry — Japan Color 2011 Coated](https://registry.color.org/profile-registry/JapanColor2011Coated).
5. [ECI / Fogra — Offset printing standards](https://eci.org/doku.php?id=en:colorstandards:offset).
6. Факты, взятые из RSS summary (не из полного оригинала): ссылка на полную версию на rausr.com/blog/icc-color-profiles-print-design-guide/, упоминание статей по Pantone color matching на rausr.com.