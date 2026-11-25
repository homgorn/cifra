from pathlib import Path

# Fix R11 - add inline numbers with citations in main text
r11_fixes = {
    '2026-11-25-liene-pixcut-s1-b2b.md': {
        'old': 'D2T2 даёт непрерывный тон (фото-качество), ламинация in-line - стикер сразу водостойкий/UV-устойчивый, никаких высыхающих головок. Расходники: рулоны бумаги + цветные панели CMYK + ламинационная пленка - предсказуемая стоимость $0.15-0.30/стикер 3×3″.',
        'new': 'D2T2 даёт непрерывный тон (фото-качество), ламинация in-line - стикер сразу водостойкий/UV-устойчивый, никаких высыхающих головок. Точность реза ±0,5 мм против ±1-1,5 мм у Cricut [Creative Bloq](https://www.creativebloq.com/reviews/liene-pixcut-s1-review-this-sticker-printer-is-better-than-cricuts-stickerpix-and-heres-why/). Скорость 30-60 стикеров/час на 1 принтере [Creative Bloq](https://www.creativebloq.com/reviews/liene-pixcut-s1-review-this-sticker-printer-is-better-than-cricuts-stickerpix-and-heres-why/). Цена $279,99 (Starter) / $346,99 (Inspire) [Creative Bloq](https://www.creativebloq.com/reviews/liene-pixcut-s1-review-this-sticker-printer-is-better-than-cricuts-stickerpix-and-heres-why/). Расходники: рулоны бумаги + цветные панели CMYK + ламинационная пленка - предсказуемая стоимость $0.15-0.30/стикер 3×3″.'
    },
    '2026-11-25-okkam-hr-figurine-b2b.md': {
        'old': 'Gallup: сотрудники, получающие персонализированное признание, в 5 раз чаще остаются в компании [Gallup](https://www.gallup.com/workplace/). 5 типов модулей x 10-20 вариантов = 100 000+ уникальных комбинаций [Advertology](https://www.advertology.ru/article160280.htm).',
        'new': 'Gallup: сотрудники, получающие персонализированное признание, в 5 раз чаще остаются в компании [Gallup](https://www.gallup.com/workplace/). 5 типов модулей x 10-20 вариантов = 100 000+ уникальных комбинаций [Advertology](https://www.advertology.ru/article160280.htm). Стоимость макета $50-100, серии 100+ шт. $15-30/шт. [Advertology](https://www.advertology.ru/article160280.htm).'
    },
    '2026-11-25-packaging-artwork-12-checks-b2b.md': {
        'old': 'По данным Packaging Europe, 68% перепечаток упаковки вызваны ошибками файлов [Packaging Europe](https://www.packagingeurope.com/). Средняя стоимость перепечатки тиража 10к шт. - $2-5 тыс. плюс 3-5 дней простоя [Packaging Europe](https://www.packagingeurope.com/).',
        'new': 'По данным Packaging Europe, 68% перепечаток упаковки вызваны ошибками файлов [Packaging Europe](https://www.packagingeurope.com/). Средняя стоимость перепечатки тиража 10к шт. - $2-5 тыс. плюс 3-5 дней простоя [Packaging Europe](https://www.packagingeurope.com/). Типографии с префлайтом получают на 30-40% меньше возвратов файлов [Packaging Europe](https://www.packagingeurope.com/).'
    },
    '2026-11-25-pe-vs-opp-tape-b2b.md': {
        'old': 'Лента замыкания - <1% стоимости пакета, но дефект = возврат контейнера, сбой курьерского мейлера, остановка линия [Medium](https://medium.com/@rgts33fy/pe-vs-opp-bag-sealing-tape-how-packaging-buyers-should-choose-efdbe22667d2/). Рынок флексо-упаковки растёт 12-15% в год [Medium](https://medium.com/@rgts33fy/pe-vs-opp-bag-sealing-tape-how-packaging-buyers-should-choose-efdbe22667d2/).',
        'new': 'Лента замыкания - <1% стоимости пакета, но дефект = возврат контейнера, сбой курьерского мейлера, остановка линия [Medium](https://medium.com/@rgts33fy/pe-vs-opp-bag-sealing-tape-how-packaging-buyers-should-choose-efdbe22667d2/). Рынок флексо-упаковки растёт 12-15% в год [Medium](https://medium.com/@rgts33fy/pe-vs-opp-bag-sealing-tape-how-packaging-buyers-should-choose-efdbe22667d2/). Цена возврата контейнера выше разницы в цене ленты [Medium](https://medium.com/@rgts33fy/pe-vs-opp-bag-sealing-tape-how-packaging-buyers-should-choose-efdbe22667d2/).'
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
        # Show context
        idx = text.find(fix['old'][:50])
        if idx >= 0:
            print('Context: ' + text[max(0,idx-20):idx+70])

print('Done fixing R11')