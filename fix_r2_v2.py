from pathlib import Path

# Fix R2 - make answer-first even shorter
r2_fixes = {
    '2026-11-25-change-orders-china-b2b.md': {
        'old': '**Суть в одном предложении.** New Retail: 7 шагов Change Order от версии до партии - убирает рассинхрон версий (60-70% споров) [New Retail](https://new-retail.ru/business/kak_soglasovyvat_izmeneniya_zakaza_s_kitayskoy_fabrikoy/).',
        'new': '**Суть в одном предложении.** New Retail: 7 шагов Change Order — убирает рассинхрон версий (60-70% споров) [New Retail](https://new-retail.ru/business/kak_soglasovyvat_izmeneniya_zakaza_s_kitayskoy_fabrikoy/).'
    },
    '2026-11-25-eu-pfas-restriction-b2b.md': {
        'old': '**Суть в одном предложении.** SEAC ECHA: мнение по PFAS 19.11.2026 - работают PPWR и REACH entry 79 с лимитами 25/250/50 ppm [Medium](https://medium.com/@lhui2892951089/seac-adopted-its-final-pfas-opinion-on-19-november-2026-what-changes-for-paper-food-packaging-and-2aaa83d83f5e/). Режимы кумулятивны.',
        'new': '**Суть в одном предложении.** SEAC ECHA: мнение PFAS 19.11.2026 — работают PPWR и REACH entry 79 (лимиты 25/250/50 ppm) [Medium](https://medium.com/@lhui2892951089/seac-adopted-its-final-pfas-opinion-on-19-november-2026-what-changes-for-paper-food-packaging-and-2aaa83d83f5e/). Режимы кумулятивны.'
    },
    '2026-11-25-liene-pixcut-s1-b2b.md': {
        'old': '**Суть в одном предложении.** Creative Bloq: Liene PixCut S1 (D2T2, 300 dpi, ±0,5 мм) превосходит Cricut StickerPix - открытая экосистема, $279-347 [Creative Bloq](https://www.creativebloq.com/reviews/liene-pixcut-s1-review-this-sticker-printer-is-better-than-cricuts-stickerpix-and-heres-why/).',
        'new': '**Суть в одном предложении.** Creative Bloq: Liene PixCut S1 (D2T2, 300 dpi) превосходит Cricut — открытая экосистема, $279-347 [Creative Bloq](https://www.creativebloq.com/reviews/liene-pixcut-s1-review-this-sticker-printer-is-better-than-cricuts-stickerpix-and-heres-why/).'
    },
}

for filename, fix in r2_fixes.items():
    path = Path('brain/wiki/merch_news/b2b/' + filename)
    text = path.read_text(encoding='utf-8')
    if fix['old'] in text:
        text = text.replace(fix['old'], fix['new'])
        path.write_text(text, encoding='utf-8')
        print('Fixed R2 in ' + filename)
    else:
        print('NOT FOUND R2 in ' + filename)
        # Show current
        idx = text.find('**Суть в одном предложении.**')
        if idx >= 0:
            print('Current: ' + text[idx:idx+200])

print('Done fixing R2')