from pathlib import Path

# Fix R11 - remaining files
fixes = {
    '2026-11-25-eu-pfas-restriction-b2b.md': {
        'find': 'Два действующих ограничения уже работают: PPWR Art. 5(5) с 12.08.2026 (25 ppb any PFAS / 250 ppb sum / 50 ppm total F) и REACH Annex XVII entry 79 с 10.10.2026 (25 ppb PFHxA+соли / 1000 ppb PFHxA-related).',
        'replace': 'Два действующих ограничения уже работают: PPWR Art. 5(5) с 12.08.2026 (25 ppb any PFAS / 250 ppb sum / 50 ppm total F) и REACH Annex XVII entry 79 с 10.10.2026 (25 ppb PFHxA+соли / 1000 ppb PFHxA-related) [Medium](https://medium.com/@lhui2892951089/seac-adopted-its-final-pfas-opinion-on-19-november-2026-what-changes-for-paper-food-packaging-and-2aaa83d83f5e/). ЕС учитывает > 10 000 PFAS веществ [Medium](https://medium.com/@lhui2892951089/seac-adopted-its-final-pfas-opinion-on-19-november-2026-what-changes-for-paper-food-packaging-and-2aaa83d83f5e/).'
    },
}

for filename, fix in fixes.items():
    path = Path('brain/wiki/merch_news/b2b/' + filename)
    text = path.read_text(encoding='utf-8')
    if fix['find'] in text:
        text = text.replace(fix['find'], fix['replace'])
        path.write_text(text, encoding='utf-8')
        print('Fixed R11 in ' + filename)
    else:
        print('NOT FOUND in ' + filename)

print('Done fixing R11')