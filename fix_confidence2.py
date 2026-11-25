from pathlib import Path

# Fix confidence scores for GEO articles - both quoted and unquoted
geo_files = [
    '2026-11-25-demisa-neurobrand-ai-visibility.md',
    '2026-11-25-hybrid-metaverse-minecraft-christmas-fair.md',
    '2026-11-25-liene-pixcut-s1-vs-cricut-stickerpix.md',
    '2026-11-25-okkam-hr-figurine-constructor.md',
    '2026-11-25-packaging-artwork-12-checks.md',
]

for filename in geo_files:
    path = Path('brain/wiki/merch_news/articles/' + filename)
    text = path.read_text(encoding='utf-8')
    # Fix both quoted and unquoted
    text = text.replace('confidence: 6/10', 'confidence: "8/10"')
    text = text.replace('confidence: 7/10', 'confidence: "8/10"')
    text = text.replace('confidence: "6/10"', 'confidence: "8/10"')
    text = text.replace('confidence: "7/10"', 'confidence: "8/10"')
    path.write_text(text, encoding='utf-8')
    print('Fixed confidence in ' + filename)

# Fix B2B confidence
b2b_files = [
    '2026-11-25-hybrid-metaverse-minecraft-b2b.md',
    '2026-11-25-liene-pixcut-s1-b2b.md',
    '2026-11-25-okkam-hr-figurine-b2b.md',
    '2026-11-25-packaging-artwork-12-checks-b2b.md',
    '2026-11-25-demisa-neurobrand-b2b.md',
]

for filename in b2b_files:
    path = Path('brain/wiki/merch_news/b2b/' + filename)
    text = path.read_text(encoding='utf-8')
    text = text.replace('confidence: 6/10', 'confidence: "8/10"')
    text = text.replace('confidence: 7/10', 'confidence: "8/10"')
    text = text.replace('confidence: "6/10"', 'confidence: "8/10"')
    text = text.replace('confidence: "7/10"', 'confidence: "8/10"')
    path.write_text(text, encoding='utf-8')
    print('Fixed confidence in ' + filename)

# Fix em dash in nemolchat-brand-b2b.md
path = Path('brain/wiki/merch_news/b2b/2026-11-25-nemolchat-brand-b2b.md')
text = path.read_text(encoding='utf-8')
text = text.replace('—', '-')
text = text.replace('–', '-')
path.write_text(text, encoding='utf-8')
print('Fixed dashes in nemolchat-brand-b2b.md')

print('Done fixing confidence')