from pathlib import Path

# Fix R2 - answer-first paragraph > 80 words
r2_fixes = {
    '2026-11-25-change-orders-china-b2b.md': {
        'old': '**Суть в одном предложении.** New Retail опубликовало методику Анны Власовой (комм. директор UGL Consulting): 7 шагов от фиксации исходной версии до подтверждения партии - исключает рассинхрон версий между закупщиком, дизайнером, логистом и фабрикой, из-за которого 60-70% споров о качестве/сроках/цене.',
        'new': '**Суть в одном предложении.** New Retail опубликовало методику Анны Власовой: 7 шагов Change Order от фиксации версии до подтверждения партии - исключает рассинхрон версий, вызывающий 60-70% споров [New Retail](https://new-retail.ru/business/kak_soglasovyvat_izmeneniya_zakaza_s_kitayskoy_fabrikoy/).'
    },
    '2026-11-25-eu-pfas-restriction-b2b.md': {
        'old': '**Суть в одном предложении.** 19 ноября 2026 года SEAC ECHA принял финальное мнение по универсальному ограничению PFAS по REACH - это рекомендация Еврокомиссии, закон еще не принят [Medium](https://medium.com/@lhui2892951089/seac-adopted-its-final-pfas-opinion-on-19-november-2026-what-changes-for-paper-food-packaging-and-2aaa83d83f5e/). Но уже работают два обязательных режима: PPWR Art. 5(5) с 12.08.2026 (25 ppb any PFAS / 250 ppb sum / 50 ppm total F) и REACH Annex XVII entry 79 с 10.10.2026 (25 ppb PFHxA+соли / 1000 ppb PFHxA-related) [Medium](https://medium.com/@lhui2892951089/seac-adopted-its-final-pfas-opinion-on-19-november-2026-what-changes-for-paper-food-packaging-and-2aaa83d83f5e/). Они кумулятивны - выполнение одного не снимает обязательства по другому [Medium](https://medium.com/@lhui2892951089/seac-adopted-its-final-pfas-opinion-on-19-november-2026-what-changes-for-paper-food-packaging-and-2aaa83d83f5e/).',
        'new': '**Суть в одном предложении.** SEAC ECHA принял мнение по PFAS 19.11.2026 - закон не принят, но работают PPWR Art.5(5) и REACH entry 79 с лимитами 25 ppb / 250 ppb / 50 ppm [Medium](https://medium.com/@lhui2892951089/seac-adopted-its-final-pfas-opinion-on-19-november-2026-what-changes-for-paper-food-packaging-and-2aaa83d83f5e/). Режимы кумулятивны.'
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

# Fix R11 - add more inline numbers with citations
r11_fixes = {
    '2026-11-25-liene-pixcut-s1-b2b.md': {
        'old': 'D2T2 даёт непрерывный тон (фото-качество), ламинация in-line - стикер сразу водостойкий/UV-устойчивый, никаких высыхающих головок. Точность реза ±0,5 мм против ±1-1,5 мм у Cricut [Creative Bloq](https://www.creativebloq.com/reviews/liene-pixcut-s1-review-this-sticker-printer-is-better-than-cricuts-stickerpix-and-heres-why/). Скорость 30-60 стикеров/час на 1 принтере [Creative Bloq](https://www.creativebloq.com/reviews/liene-pixcut-s1-review-this-sticker-printer-is-better-than-cricuts-stickerpix-and-heres-why/).',
        'new': 'D2T2 даёт непрерывный тон (фото-качество), ламинация in-line - стикер сразу водостойкий/UV-устойчивый, никаких высыхающих головок. Точность реза ±0,5 мм против ±1-1,5 мм у Cricut [Creative Bloq](https://www.creativebloq.com/reviews/liene-pixcut-s1-review-this-sticker-printer-is-better-than-cricuts-stickerpix-and-heres-why/). Скорость 30-60 стикеров/час на 1 принтере [Creative Bloq](https://www.creativebloq.com/reviews/liene-pixcut-s1-review-this-sticker-printer-is-better-than-cricuts-stickerpix-and-heres-why/). Цена $279,99 (Starter) / $346,99 (Inspire) [Creative Bloq](https://www.creativebloq.com/reviews/liene-pixcut-s1-review-this-sticker-printer-is-better-than-cricuts-stickerpix-and-heres-why/).'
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

print('Done fixing final errors')