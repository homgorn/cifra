import re
from pathlib import Path

# Fix em/en dashes in all new articles
for folder in ['brain/wiki/merch_news/articles', 'brain/wiki/merch_news/b2b']:
    for f in Path(folder).glob('2026-11-25-*.md'):
        text = f.read_text(encoding='utf-8')
        # Replace em dash and en dash with hyphen
        text = text.replace('—', '-')
        text = text.replace('–', '-')
        f.write_text(text, encoding='utf-8')
        print(f'Fixed dashes in {f}')
print('Done fixing dashes')