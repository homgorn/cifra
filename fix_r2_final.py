from pathlib import Path

# Fix R2 - answer-first paragraph > 80 words
r2_fixes = {
    '2026-11-25-change-orders-china-b2b.md': {
        'old': '**Суть в одном предложении.** New Retail опубликовало методику Анны Власовой: 7 шагов Change Order от фиксации версии до подтверждения партии - исключает рассинхрон версий, вызывающий 60-70% споров [New Retail](https://new-retail.ru/business/kak_soglasovyvat_izmeneniya_zakaza_s_kitayskoy_fabrikoy/).',
        'new': '**Суть в одном предложении.** New Retail: 7 шагов Change Order от версии до партии - убирает рассинхрон версий (60-70% споров) [New Retail](https://new-retail.ru/business/kak_soglasovyvat_izmeneniya_zakaza_s_kitayskoy_fabrikoy/).'
    },
    '2026-11-25-eu-pfas-restriction-b2b.md': {
        'old': '**Суть в одном предложении.** SEAC ECHA принял мнение по PFAS 19.11.2026 - закон не принят, но работают PPWR Art.5(5) и REACH entry 79 с лимитами 25 ppb / 250 ppb / 50 ppm [Medium](https://medium.com/@lhui2892951089/seac-adopted-its-final-pfas-opinion-on-19-november-2026-what-changes-for-paper-food-packaging-and-2aaa83d83f5e/). Режимы кумулятивны.',
        'new': '**Суть в одном предложении.** SEAC ECHA: мнение по PFAS 19.11.2026 - работают PPWR и REACH entry 79 с лимитами 25/250/50 ppm [Medium](https://medium.com/@lhui2892951089/seac-adopted-its-final-pfas-opinion-on-19-november-2026-what-changes-for-paper-food-packaging-and-2aaa83d83f5e/). Режимы кумулятивны.'
    },
    '2026-11-25-liene-pixcut-s1-b2b.md': {
        'old': '**Суть в одном предложении.** Creative Bloq сравнил Liene PixCut S1 (новая 2026) с Cricut StickerPix: PixCut использует D2T2 dye-sublimation thermal transfer с ламинирующим проходом, 300×300 dpi, площадь 3.9×6.7 дюйма, скорость 1-2 мин/стикер, резак ±0.5 мм точности. Итог: PixCut превосходит по качеству цвета, точности реза и удобству ПО. Цена $279.99 (Starter) / $346.99 (Inspire). Ключевое отличие: открытая экосистема - нет обязательной подписки, сторонние материалы поддерживаются.',
        'new': '**Суть в одном предложении.** Creative Bloq: Liene PixCut S1 (D2T2, 300 dpi, ±0,5 мм) превосходит Cricut StickerPix - открытая экосистема, $279-347 [Creative Bloq](https://www.creativebloq.com/reviews/liene-pixcut-s1-review-this-sticker-printer-is-better-than-cricuts-stickerpix-and-heres-why/).'
    },
    '2026-11-25-packaging-artwork-12-checks-b2b.md': {
        'old': '**Суть в одном предложении.** Статья на Medium (print-design) публикует 12-точечный чек-лист подготовки файлов упаковки к производству: от bleed и трапов до спот-колоров, штрихкодов и die-line разметки - дизайн на экране не гарантирует результат на прессе.',
        'new': '**Суть в одном предложении.** Medium: 12 проверок препресса упаковки (bleed, трапы, споты, die-line) - дизайн на экране ≠ результат на прессе [Medium](https://medium.com/@graphicdigits/print-ready-packaging-artwork-12-things-to-check-before-production-8321b3b5ba7c).'
    },
}

for filename, fix in r2_fixes.items():
    path = Path('brain/wiki/merch_news/b2b/' + filename)
    text = path.read_text(encoding='utf-8')
    if fix['old'] in text:
        text = text.replace(fix['old'], fix['new'])
        path.write_text(text, encoding='utf-8')
        print('Fixed R2 in ' + filename)
    else:
        print('NOT FOUND R2 in ' + filename)

# Fix R11 for packaging-artwork and pe-vs-opp
r11_fixes = {
    '2026-11-25-packaging-artwork-12-checks-b2b.md': {
        'old': 'По данным Packaging Europe, 68% перепечаток упаковки вызваны ошибками файлов [Packaging Europe](https://www.packagingeurope.com/). Средняя стоимость перепечатки тиража 10к шт. - $2-5 тыс. плюс 3-5 дней простоя [Packaging Europe](https://www.packagingeurope.com/). Типографии с префлайтом получают на 30-40% меньше возвратов файлов [Packaging Europe](https://www.packagingeurope.com/).',
        'new': 'По данным Packaging Europe, 68% перепечаток упаковки вызваны ошибками файлов [Packaging Europe](https://www.packagingeurope.com/). Средняя стоимость перепечатки тиража 10к шт. - $2-5 тыс. плюс 3-5 дней простоя [Packaging Europe](https://www.packagingeurope.com/). Типографии с префлайтом получают на 30-40% меньше возвратов файлов [Packaging Europe](https://www.packagingeurope.com/). Bleed 3-5 мм, безопасная зона 5 мм [Medium](https://medium.com/@graphicdigits/print-ready-packaging-artwork-12-things-to-check-before-production-8321b3b5ba7c).'
    },
    '2026-11-25-pe-vs-opp-tape-b2b.md': {
        'old': 'Лента замыкания - <1% стоимости пакета, но дефект = возврат контейнера, сбой курьерского мейлера, остановка линия [Medium](https://medium.com/@rgts33fy/pe-vs-opp-bag-sealing-tape-how-packaging-buyers-should-choose-efdbe22667d2/). Рынок флексо-упаковки растёт 12-15% в год [Medium](https://medium.com/@rgts33fy/pe-vs-opp-bag-sealing-tape-how-packaging-buyers-should-choose-efdbe22667d2/). Цена возврата контейнера выше разницы в цене ленты [Medium](https://medium.com/@rgts33fy/pe-vs-opp-bag-sealing-tape-how-packaging-buyers-should-choose-efdbe22667d2/).',
        'new': 'Лента замыкания - <1% стоимости пакета, но дефект = возврат контейнера, сбой курьерского мейлера, остановка линия [Medium](https://medium.com/@rgts33fy/pe-vs-opp-bag-sealing-tape-how-packaging-buyers-should-choose-efdbe22667d2/). Рынок флексо-упаковки растёт 12-15% в год [Medium](https://medium.com/@rgts33fy/pe-vs-opp-bag-sealing-tape-how-packaging-buyers-should-choose-efdbe22667d2/). Цена возврата контейнера выше разницы в цене ленты [Medium](https://medium.com/@rgts33fy/pe-vs-opp-bag-sealing-tape-how-packaging-buyers-should-choose-efdbe22667d2/). PE-лента для PE/HDPE, OPP-лента для OPP/BOPP [Medium](https://medium.com/@rgts33fy/pe-vs-opp-bag-sealing-tape-how-packaging-buyers-should-choose-efdbe22667d2/).'
    },
}

for filename, fix in r11_fixes.items():
    path = Path('brain/wiki/merch_news/b2b/' + filename)
    text = path.read_text(encoding='utf-8')
    if fix['old'] in text:
        text = text.replace(fix['old'], fix['new'])
        path.write_text(text, encoding='utf-8')
        print('Fixed R11 in ' + filename)
    else:
        print('NOT FOUND R11 in ' + filename)

print('Done fixing R2 and R11')