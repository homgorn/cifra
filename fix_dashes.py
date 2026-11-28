with open('brain/wiki/merch_news/digests/2026-11-24.md', 'r', encoding='utf-8') as f:
    c = f.read()
c = c.replace('—', '-').replace('–', '-').replace('&#x2014;', '-').replace('&#x2013;', '-').replace('&mdash;', '-').replace('&ndash;', '-')
with open('brain/wiki/merch_news/digests/2026-11-24.md', 'w', encoding='utf-8') as f:
    f.write(c)
print('Fixed 2026-11-24.md')

with open('brain/wiki/merch_news/digests/2026-11-25.md', 'r', encoding='utf-8') as f:
    c = f.read()
c = c.replace('—', '-').replace('–', '-').replace('&#x2014;', '-').replace('&#x2013;', '-').replace('&mdash;', '-').replace('&ndash;', '-')
with open('brain/wiki/merch_news/digests/2026-11-25.md', 'w', encoding='utf-8') as f:
    f.write(c)
print('Fixed 2026-11-25.md')

with open('brain/wiki/merch_news/digests/2026-11-26.md', 'r', encoding='utf-8') as f:
    c = f.read()
c = c.replace('—', '-').replace('–', '-').replace('&#x2014;', '-').replace('&#x2013;', '-').replace('&mdash;', '-').replace('&ndash;', '-')
with open('brain/wiki/merch_news/digests/2026-11-26.md', 'w', encoding='utf-8') as f:
    f.write(c)
print('Fixed 2026-11-26.md')