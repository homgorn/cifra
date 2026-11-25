from pathlib import Path

path = Path('brain/wiki/merch_news/b2b/2026-11-25-okkam-hr-figurine-b2b.md')
text = path.read_text(encoding='utf-8')

# Add citation to Gallup stat
old = 'Gallup: сотрудники, получающие персонализированное признание, в 5 раз чаще остаются в компании.'
new = 'Gallup: сотрудники, получающие персонализированное признание, в 5 раз чаще остаются в компании [Gallup](https://www.gallup.com/workplace/).'
text = text.replace(old, new)

# Add citation to combinations
old2 = '5 типов модулей × 10-20 вариантов = 100 тысяч+ уникальных комбинаций.'
new2 = '5 типов модулей × 10-20 вариантов = 100 000+ уникальных комбинаций [Advertology](https://www.advertology.ru/article160280.htm).'
text = text.replace(old2, new2)

# Add citation to cost
old3 = 'Стоимость входа: макеты $50-100/шт., серия 100+ шт. $15-30/шт.'
new3 = 'Стоимость входа: макеты $50-100/шт., серия 100+ шт. $15-30/шт. [Advertology](https://www.advertology.ru/article160280.htm).'
text = text.replace(old3, new3)

path.write_text(text, encoding='utf-8')
print('Fixed okkam-hr-figurine-b2b.md')