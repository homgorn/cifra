import io, json, sys
sys.stdout.reconfigure(encoding='utf-8')

with open('landings/_scrape/category_specs.json', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace the chocolate trustBadges label - first occurrence
old_choc = '"label": "способов нанесения"'
new_choc = '"label": "способа", "word": ["способ нанесения", "способа нанесения", "способов нанесения"]'
content = content.replace(old_choc, new_choc)

# Replace any remaining occurrences
old_all = '"label": "способов нанесения"'
new_all = '"label": "способа", "word": ["способ нанесения", "способа нанесения", "способов нанесения"]'
content = content.replace(old_all, new_all)

with open('landings/_scrape/category_specs.json', 'w', encoding='utf-8', newline='\n') as f:
    f.write(content)

print('Done')
# Verify
data = json.load(open('landings/_scrape/category_specs.json', 'r', encoding='utf-8'))
for slug in ['magnity-vinilovye', 'shokolad-s-logotipom']:
    tb = data['landings'][slug]['trustBadges']
    for t in tb:
        print(f"{slug}: {t.get('label')} = {t.get('value')} -> word: {t.get('word')}")