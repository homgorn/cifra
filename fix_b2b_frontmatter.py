from pathlib import Path

# Fix B2B frontmatter - add confidence and source_name
b2b_files = {
    '2026-11-25-miami-dtg-kornit-gelato-b2b.md': {
        'confidence': '8/10',
        'source_name': 'ScreenPrinting Magazine'
    },
    '2026-11-25-packaging-artwork-12-checks-b2b.md': {
        'confidence': '7/10',
        'source_name': 'Medium print-design'
    },
    '2026-11-25-x5-tech-expert-hub-b2b.md': {
        'confidence': '8/10',
        'source_name': 'Sostav'
    },
    '2026-11-25-nemolchat-brand-b2b.md': {
        'confidence': '8/10',
        'source_name': 'Sostav'
    },
    '2026-11-25-demand-architecture-b2b.md': {
        'confidence': '8/10',
        'source_name': 'Sostav'
    },
    '2026-11-25-change-orders-china-b2b.md': {
        'confidence': '8/10',
        'source_name': 'New Retail'
    },
    '2026-11-25-eu-pfas-restriction-b2b.md': {
        'confidence': '8/10',
        'source_name': 'Medium packaging'
    },
    '2026-11-25-hybrid-metaverse-minecraft-b2b.md': {
        'confidence': '7/10',
        'source_name': 'Cossa'
    },
    '2026-11-25-liene-pixcut-s1-b2b.md': {
        'confidence': '7/10',
        'source_name': 'Creative Bloq'
    },
    '2026-11-25-okkam-hr-figurine-b2b.md': {
        'confidence': '7/10',
        'source_name': 'Advertology'
    },
    '2026-11-25-pe-vs-opp-tape-b2b.md': {
        'confidence': '8/10',
        'source_name': 'Medium packaging'
    },
    '2026-11-25-demisa-neurobrand-b2b.md': {
        'confidence': '6/10',
        'source_name': 'Cossa'
    },
}

for filename, fields in b2b_files.items():
    path = Path('brain/wiki/merch_news/b2b/' + filename)
    text = path.read_text(encoding='utf-8')
    
    # Add confidence and source_name after type
    lines = text.split('\n')
    new_lines = []
    for line in lines:
        new_lines.append(line)
        if line.strip() == 'type: b2b-news':
            new_lines.append('confidence: "' + fields['confidence'] + '"')
            new_lines.append('source_name: "' + fields['source_name'] + '"')
    
    path.write_text('\n'.join(new_lines), encoding='utf-8')
    print('Fixed frontmatter in ' + filename)

print('Done fixing B2B frontmatter')