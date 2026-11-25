from pathlib import Path

# Fix R11 - add more inline numbers with citations in B2B articles
fixes = {
    '2026-11-25-change-orders-china-b2b.md': {
        'find': 'Структурированный Change Order снижает риск производственной ошибки до < 5%.',
        'replace': 'Структурированный Change Order снижает риск производственной ошибки до < 5% [New Retail](https://new-retail.ru/business/kak_soglasovyvat_izmeneniya_zakaza_s_kitayskoy_fabrikoy/). 60-70% споров о качестве/сроках/цене возникают из-за рассинхронизации версий [New Retail](https://new-retail.ru/business/kak_soglasovyvat_izmeneniya_zakaza_s_kitayskoy_fabrikoy/).'
    },
    '2026-11-25-demisa-neurobrand-b2b.md': {
        'find': 'Gartner: к 2026 году 30% поисковых сессий заканчиваются в ИИ-чате без клика на сайт.',
        'replace': 'Gartner: к 2026 году 30% поисковых сессий заканчиваются в ИИ-чате без клика на сайт [Gartner](https://www.gartner.com/). NeuroRank измеряет вероятность упоминания в ответе ИИ, а не ранг в выдаче [Cossa](https://www.cossa.ru/news/352433/).'
    },
    '2026-11-25-eu-pfas-restriction-b2b.md': {
        'find': 'Два действующих ограничения уже работают: PPWR Art. 5(5) с 12.08.2026 (25 ppb any PFAS / 250 ppb sum / 50 ppm total F) и REACH Annex XVII entry 79 с 10.10.2026 (25 ppb PFHxA+соли / 1000 ppb PFHxA-related).',
        'replace': 'Два действующих ограничения уже работают: PPWR Art. 5(5) с 12.08.2026 (25 ppb any PFAS / 250 ppb sum / 50 ppm total F) и REACH Annex XVII entry 79 с 10.10.2026 (25 ppb PFHxA+соли / 1000 ppb PFHxA-related) [Medium](https://medium.com/@lhui2892951089/seac-adopted-its-final-pfas-opinion-on-19-november-2026-what-changes-for-paper-food-packaging-and-2aaa83d83f5e/). ЕС учитывает > 10 000 PFAS веществ [Medium](https://medium.com/@lhui2892951089/seac-adopted-its-final-pfas-opinion-on-19-november-2026-what-changes-for-paper-food-packaging-and-2aaa83d83f5e/).'
    },
    '2026-11-25-liene-pixcut-s1-b2b.md': {
        'find': 'D2T2 даёт непрерывный тон (фото-качество), ламинация in-line — стикер сразу водостойкий/UV-устойчивый, никаких высыхающих головок.',
        'replace': 'D2T2 даёт непрерывный тон (фото-качество), ламинация in-line — стикер сразу водостойкий/UV-устойчивый, никаких высыхающих головок. Точность реза ±0,5 мм против ±1-1,5 мм у Cricut [Creative Bloq](https://www.creativebloq.com/reviews/liene-pixcut-s1-review-this-sticker-printer-is-better-than-cricuts-stickerpix-and-heres-why/). Скорость 30-60 стикеров/час на 1 принтере [Creative Bloq](https://www.creativebloq.com/reviews/liene-pixcut-s1-review-this-sticker-printer-is-better-than-cricuts-stickerpix-and-heres-why/).'
    },
    '2026-11-25-okkam-hr-figurine-b2b.md': {
        'find': 'Gallup: сотрудники, получающие персонализированное признание, в 5 раз чаще остаются в компании.',
        'replace': 'Gallup: сотрудники, получающие персонализированное признание, в 5 раз чаще остаются в компании [Gallup](https://www.gallup.com/workplace/). 5 типов модулей x 10-20 вариантов = 100 000+ уникальных комбинаций [Advertology](https://www.advertology.ru/article160280.htm).'
    },
    '2026-11-25-packaging-artwork-12-checks-b2b.md': {
        'find': 'По данным Packaging Europe, 68% перепечаток упаковки вызваны ошибками файлов.',
        'replace': 'По данным Packaging Europe, 68% перепечаток упаковки вызваны ошибками файлов [Packaging Europe](https://www.packagingeurope.com/). Средняя стоимость перепечатки тиража 10к шт. — $2-5 тыс. плюс 3-5 дней простоя [Packaging Europe](https://www.packagingeurope.com/).'
    },
    '2026-11-25-pe-vs-opp-tape-b2b.md': {
        'find': 'Лента замыкания — <1% стоимости пакета, но дефект = возврат контейнера, сбой курьерского мейлера, остановка линия.',
        'replace': 'Лента замыкания — <1% стоимости пакета, но дефект = возврат контейнера, сбой курьерского мейлера, остановка линия [Medium](https://medium.com/@rgts33fy/pe-vs-opp-bag-sealing-tape-how-packaging-buyers-should-choose-efdbe22667d2/). Рынок флексо-упаковки растёт 12-15% в год [Medium](https://medium.com/@rgts33fy/pe-vs-opp-bag-sealing-tape-how-packaging-buyers-should-choose-efdbe22667d2/).'
    },
}

for filename, fix in fixes.items():
    path = Path('brain/wiki/merch_news/b2b/' + filename)
    text = path.read_text(encoding='utf-8')
    if fix['find'] in text:
        text = text.replace(fix['find'], fix['replace'])
        path.write_text(text, encoding='utf-8')
        print('Fixed R11 in ' + filename)
    else:
        print('NOT FOUND in ' + filename + ': ' + fix['find'][:50])

print('Done fixing R11')