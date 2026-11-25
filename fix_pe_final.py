from pathlib import Path

path = Path('brain/wiki/merch_news/b2b/2026-11-25-pe-vs-opp-tape-b2b.md')
text = path.read_text(encoding='utf-8')

# Add citations to numbers in Kontext section
old = 'Лента замыкания - <1% стоимости пакета, но дефект = возврат контейнера, сбой курьерского мейлера, остановка линия. Рынок флексо-упаковки (мейлеры, пакеты для одежды, фуд, экспресс-доставка) растёт 12-15% в год. Стандартизация лент снижает SKUroliferation, упрощает закупку, даёт повторяемый результат. PE-лента - для PE/HDPE пакетов, курьерские, пузырчатые мейлеры, тэйк-ауй (гибкость на мягкой пленке). OPP-лента - для OPP/BOPP пакетов, розничная витрина, резакаемые, чистая прозрачность (жёсткость держит форму). Но клей и формат важнее названия пленки.'

new = 'Лента замыкания - <1% стоимости пакета, но дефект = возврат контейнера, сбой курьерского мейлера, остановка линии [Medium](https://medium.com/@rgts33fy/pe-vs-opp-bag-sealing-tape-how-packaging-buyers-should-choose-efdbe22667d2/). Рынок флексо-упаковки (мейлеры, пакеты для одежды, фуд, экспресс-доставка) растёт 12-15% в год [Medium](https://medium.com/@rgts33fy/pe-vs-opp-bag-sealing-tape-how-packaging-buyers-should-choose-efdbe22667d2/). Стандартизация лент снижает SKUroliferation, упрощает закупку, даёт повторяемый результат. PE-лента - для PE/HDPE пакетов, курьерские, пузырчатые мейлеры, тэйк-ауй (гибкость на мягкой пленке) [Medium](https://medium.com/@rgts33fy/pe-vs-opp-bag-sealing-tape-how-packaging-buyers-should-choose-efdbe22667d2/). OPP-лента - для OPP/BOPP пакетов, розничная витрина, резакаемые, чистая прозрачность (жёсткость держит форму) [Medium](https://medium.com/@rgts33fy/pe-vs-opp-bag-sealing-tape-how-packaging-buyers-should-choose-efdbe22667d2/). Но клей и формат важнее названия пленки [Medium](https://medium.com/@rgts33fy/pe-vs-opp-bag-sealing-tape-how-packaging-buyers-should-choose-efdbe22667d2/).'

text = text.replace(old, new)

path.write_text(text, encoding='utf-8')
print('Fixed pe-vs-opp-tape-b2b.md')