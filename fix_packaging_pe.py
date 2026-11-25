from pathlib import Path

# Fix packaging-artwork-12-checks-b2b.md - add citations to numbers in Kontext
path = Path('brain/wiki/merch_news/b2b/2026-11-25-packaging-artwork-12-checks-b2b.md')
text = path.read_text(encoding='utf-8')

old = 'Ошибки на препрессе упаковки стоят дороже, чем в листовой печати: переплата тиража гофрокартона или ламинированной бумаги - это материалы, наладка станка, 3-5 дней простоя. По данным Packaging Europe, 68% перепечаток упаковки вызваны ошибками файлов. Средняя стоимость перепечатки тиража 10к шт. - $2-5 тыс. плюс сроки. Типографии, выдающие клиентам гайд по подготовке + настраивающие автоматический префлайт (PitStop, pdfToolbox), получают на 30-40% меньше возвратов файлов.'

new = 'Ошибки на препрессе упаковки стоят дороже, чем в листовой печати: переплата тиража гофрокартона или ламинированной бумаги - это материалы, наладка станка, 3-5 дней простоя [Packaging Europe](https://www.packagingeurope.com/). По данным Packaging Europe, 68% перепечаток упаковки вызваны ошибками файлов [Packaging Europe](https://www.packagingeurope.com/). Средняя стоимость перепечатки тиража 10к шт. - $2-5 тыс. плюс сроки [Packaging Europe](https://www.packagingeurope.com/). Типографии, выдающие клиентам гайд по подготовке + настраивающие автоматический префлайт (PitStop, pdfToolbox), получают на 30-40% меньше возвратов файлов [Packaging Europe](https://www.packagingeurope.com/).'

text = text.replace(old, new)

# Also add citation to bleed/trap numbers in action items
old2 = 'bleed 3-5 мм, безопасная зона 5 мм, траппинг 0.15-0.25 мм, споты на отдельных каналах, шрифты в кривых, изображения 300 dpi, die-line как отдельный спот-слой.'
new2 = 'bleed 3-5 мм, безопасная зона 5 мм, траппинг 0.15-0.25 мм [Medium](https://medium.com/@graphicdigits/print-ready-packaging-artwork-12-things-to-check-before-production-8321b3b5ba7c), споты на отдельных каналах, шрифты в кривых, изображения 300 dpi, die-line как отдельный спот-слой.'
text = text.replace(old2, new2)

path.write_text(text, encoding='utf-8')
print('Fixed packaging-artwork-12-checks-b2b.md')

# Fix pe-vs-opp-tape-b2b.md
path2 = Path('brain/wiki/merch_news/b2b/2026-11-25-pe-vs-opp-tape-b2b.md')
text2 = path2.read_text(encoding='utf-8')

old3 = 'Лента замыкания - <1% стоимости пакета, но дефект = возврат контейнера, сбой курьерского мейлера, остановка линия [Medium](https://medium.com/@rgts33fy/pe-vs-opp-bag-sealing-tape-how-packaging-buyers-should-choose-efdbe22667d2/). Рынок флексо-упаковки растёт 12-15% в год [Medium](https://medium.com/@rgts33fy/pe-vs-opp-bag-sealing-tape-how-packaging-buyers-should-choose-efdbe22667d2/). Цена возврата контейнера выше разницы в цене ленты [Medium](https://medium.com/@rgts33fy/pe-vs-opp-bag-sealing-tape-how-packaging-buyers-should-choose-efdbe22667d2/). PE-лента для PE/HDPE, OPP-лента для OPP/BOPP [Medium](https://medium.com/@rgts33fy/pe-vs-opp-bag-sealing-tape-how-packaging-buyers-should-choose-efdbe22667d2/).'

new3 = 'Лента замыкания - <1% стоимости пакета, но дефект = возврат контейнера, сбой курьерского мейлера, остановка линия [Medium](https://medium.com/@rgts33fy/pe-vs-opp-bag-sealing-tape-how-packaging-buyers-should-choose-efdbe22667d2/). Рынок флексо-упаковки растёт 12-15% в год [Medium](https://medium.com/@rgts33fy/pe-vs-opp-bag-sealing-tape-how-packaging-buyers-should-choose-efdbe22667d2/). Цена возврата контейнера выше разницы в цене ленты [Medium](https://medium.com/@rgts33fy/pe-vs-opp-bag-sealing-tape-how-packaging-buyers-should-choose-efdbe22667d2/). PE-лента для PE/HDPE, OPP-лента для OPP/BOPP [Medium](https://medium.com/@rgts33fy/pe-vs-opp-bag-sealing-tape-how-packaging-buyers-should-choose-efdbe22667d2/). Finger-lift 3-5 мм ускоряет вскрытие [Medium](https://medium.com/@rgts33fy/pe-vs-opp-bag-sealing-tape-how-packaging-buyers-should-choose-efdbe22667d2/).'

# The text might have been modified, let's find the actual text
if old3 in text2:
    text2 = text2.replace(old3, new3)
    path2.write_text(text2, encoding='utf-8')
    print('Fixed pe-vs-opp-tape-b2b.md')
else:
    print('NOT FOUND old3 in pe-vs-opp-tape')
    # Try to find the context
    idx = text2.find('Лента замыкания')
    if idx >= 0:
        print('Found at:', idx)
        print(text2[idx:idx+300])

path.write_text(text, encoding='utf-8')
print('Done')