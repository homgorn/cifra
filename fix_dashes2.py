import re

# Fix 2026-11-14 digest
with open('data/news/digest/2026-11-14.md', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace all em-dashes in the content
content = content.replace('\u2014', '-')

with open('data/news/digest/2026-11-14.md', 'w', encoding='utf-8') as f:
    f.write(content)

print("Fixed data/news/digest/2026-11-14.md")

# Also fix the wiki digest
with open('brain/wiki/merch_news/digests/2026-11-14.md', 'r', encoding='utf-8') as f:
    content = f.read()

content = content.replace('\u2014', '-')

with open('brain/wiki/merch_news/digests/2026-11-14.md', 'w', encoding='utf-8') as f:
    f.write(content)

print("Fixed brain/wiki/merch_news/digests/2026-11-14.md")

print("All done")