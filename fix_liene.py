from pathlib import Path

path = Path('brain/wiki/merch_news/b2b/2026-11-25-liene-pixcut-s1-b2b.md')
text = path.read_text(encoding='utf-8')

# Replace em dash with hyphen in answer-first
old = '**Суть в одном предложении.** Creative Bloq: Liene PixCut S1 (D2T2, 300 dpi) превосходит Cricut — открытая экосистема, $279-347 [Creative Bloq](https://www.creativebloq.com/reviews/liene-pixcut-s1-review-this-sticker-printer-is-better-than-cricuts-stickerpix-and-heres-why/).'
new = '**Суть в одном предложении.** Creative Bloq: Liene PixCut S1 (D2T2, 300 dpi) превосходит Cricut - открытая экосистема, $279-347 [Creative Bloq](https://www.creativebloq.com/reviews/liene-pixcut-s1-review-this-sticker-printer-is-better-than-cricuts-stickerpix-and-heres-why/).'

text = text.replace(old, new)

# Also replace any remaining em dashes in the file
text = text.replace('—', '-')

path.write_text(text, encoding='utf-8')
print('Fixed liene-pixcut-s1-b2b.md')