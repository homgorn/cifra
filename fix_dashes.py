import re

# Fix 2026-11-14 wiki digest
with open('brain/wiki/merch_news/digests/2026-11-14.md', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace all em-dashes in the content
content = content.replace('\u2014', '-')

with open('brain/wiki/merch_news/digests/2026-11-14.md', 'w', encoding='utf-8') as f:
    f.write(content)

print("Fixed 2026-11-14 wiki digest")

# Fix 2026-11-13 wiki digest
with open('brain/wiki/merch_news/digests/2026-11-13.md', 'r', encoding='utf-8') as f:
    content = f.read()

content = content.replace('\u2014', '-')

with open('brain/wiki/merch_news/digests/2026-11-13.md', 'w', encoding='utf-8') as f:
    f.write(content)

print("Fixed 2026-11-13 wiki digest")

# Also fix data/news/digest files
for fname in ['2026-11-13.md', '2026-11-14.md']:
    with open(f'data/news/digest/{fname}', 'r', encoding='utf-8') as f:
        content = f.read()
    content = content.replace('\u2014', '-')
    with open(f'data/news/digest/{fname}', 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Fixed data/news/digest/{fname}")

print("All done")