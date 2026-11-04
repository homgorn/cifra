import io, json, sys
sys.stdout.reconfigure(encoding='utf-8')
with open('landings/_scrape/category_specs.json', 'r', encoding='utf-8') as f:
    data = json.load(f)
mag = data['landings']['magnity-vinilovye']
for i, t in enumerate(mag['trustBadges']):
    print(f'{i}: label={t.get("label")}, value={t.get("value")}, word={t.get("word")}')