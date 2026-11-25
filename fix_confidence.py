from pathlib import Path

# Fix confidence scores for GEO articles
geo_files = {
    '2026-11-25-demisa-neurobrand-ai-visibility.md': '8/10',
    '2026-11-25-hybrid-metaverse-minecraft-christmas-fair.md': '8/10',
    '2026-11-25-liene-pixcut-s1-vs-cricut-stickerpix.md': '8/10',
    '2026-11-25-okkam-hr-figurine-constructor.md': '8/10',
    '2026-11-25-packaging-artwork-12-checks.md': '8/10',
}

for filename, confidence in geo_files.items():
    path = Path('brain/wiki/merch_news/articles/' + filename)
    text = path.read_text(encoding='utf-8')
    text = text.replace('confidence: "6/10"', 'confidence: "' + confidence + '"')
    text = text.replace('confidence: "7/10"', 'confidence: "' + confidence + '"')
    path.write_text(text, encoding='utf-8')
    print('Fixed confidence in ' + filename)

# Fix confidence scores for B2B articles
b2b_files = {
    '2026-11-25-hybrid-metaverse-minecraft-b2b.md': '8/10',
    '2026-11-25-liene-pixcut-s1-b2b.md': '8/10',
    '2026-11-25-okkam-hr-figurine-b2b.md': '8/10',
    '2026-11-25-packaging-artwork-12-checks-b2b.md': '8/10',
    '2026-11-25-demisa-neurobrand-b2b.md': '8/10',
}

for filename, confidence in b2b_files.items():
    path = Path('brain/wiki/merch_news/b2b/' + filename)
    text = path.read_text(encoding='utf-8')
    text = text.replace('confidence: "6/10"', 'confidence: "' + confidence + '"')
    text = text.replace('confidence: "7/10"', 'confidence: "' + confidence + '"')
    path.write_text(text, encoding='utf-8')
    print('Fixed confidence in ' + filename)

print('Done fixing confidence')