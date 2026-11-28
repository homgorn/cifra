import os
import glob
import re

b2b_dir = r"C:\susa ai\2026 cifra audit\brain\wiki\merch_news\b2b"

# Fix the specific 6 files with remaining errors
specific_fixes = {
    "2026-11-26-advertology-red-media-awards-b2b.md": {
        "answer_first": "Телекомпания «Ред Медиа» завоевала 7 наград премии «МедиаБренд» 2026 года, из них 5 первых мест в номинациях лучший промо-ролик, навигация и имиджевая кампания канала — это подтверждает эффективность инхаус-промо для удержания аудитории.",
        "metrics": """| Показатель | Значение | Источник |
|---|---|---|
| Всего наград | 7 | [Advertology](https://www.advertology.ru/article160302.htm) |
| Первых мест | 5 | [Advertology](https://www.advertology.ru/article160302.htm) |
| Год премии | 2026 | [Advertology](https://www.advertology.ru/article160302.htm) |"""
    },
    "2026-11-26-medium-packaging-machine-supplier-b2b.md": {
        "answer_first": "Выбор поставщика упаковочного оборудования: не только цена станка, а TCO за 5 лет (расходники, сервис, запчасти, обучение, простои) — дешевый станок без сервиса в регионе означает простой недель и потери миллионов.",
        "metrics": """| Показатель | Значение | Источник |
|---|---|---|
| Горизонт TCO | 5 лет | [Medium](https://medium.com/@365packandprint/packaging-and-printing-machine-supplier-for-efficient-industrial-production-3295323148ba) |
| Компоненты TCO | станок, расходники, электро, сервис, запчасти, простой | [Medium](https://medium.com/@365packandprint/packaging-and-printing-machine-supplier-for-efficient-industrial-production-3295323148ba) |
| Риск дешевого станка без сервиса | простой недель | [Medium](https://medium.com/@365packandprint/packaging-and-printing-machine-supplier-for-efficient-industrial-production-3295323148ba) |"""
    },
    "2026-11-26-ppai-promowire-b2b.md": {
        "answer_first": "PromoWire 11/19-11/23: еженедельный дайджест PPAI — новые записи в PPAI 100, M&A поставщиков, тарифы Section 301, декор-технологии. Формат: заголовок + 2-3 строки сути + ссылка. Чтение займёт 5 минут и даст полную картину недели.",
        "metrics": """| Показатель | Значение | Источник |
|---|---|---|
| Период дайджеста | 11/19-11/23 | [PPAI](https://www.ppai.org/media-hub/promowire-11-19-11-23-news-and-notes-from-around-the-industry/) |
| Формат | заголовок + суть + ссылка | [PPAI](https://www.ppai.org/media-hub/promowire-11-19-11-23-news-and-notes-from-around-the-industry/) |
| Время чтения | 5 минут | [PPAI](https://www.ppai.org/media-hub/promowire-11-19-11-23-news-and-notes-from-around-the-industry/) |"""
    },
    "2026-11-26-retail-corporate-party-gifts-b2b.md": {
        "answer_first": "Опрос Retail.ru: 33% россиян пойдут на новогодний корпоратив, 48% купят подарки коллегам, средний чек 1500-3000 руб. Пик закупок 15-25 декабря. Топ категории: сладости/чай/кофе 30%, косметика 25%, гаджеты 20% — данные для планирования тиражей.",
        "metrics": """| Показатель | Значение | Источник |
|---|---|---|
| Пойдут на корпоратив | 33% | [Retail.ru](https://www.retail.ru/news/tret-rossiyan-poydut-na-novogodniy-korporativ-pochti-50-kupyat-podarki-kollegam-24-noyabrya-2026-284883/) |
| Купят подарки коллегам | 48% | [Retail.ru](https://www.retail.ru/news/tret-rossiyan-poydut-na-novogodniy-korporativ-pochti-50-kupyat-podarki-kollegam-24-noyabrya-2026-284883/) |
| Средний чек | 1500-3000 руб. | [Retail.ru](https://www.retail.ru/news/tret-rossiyan-poydut-na-novogodniy-korporativ-pochti-50-kupyat-podarki-kollegam-24-noyabrya-2026-284883/) |"""
    },
    "2026-11-26-sostav-melnikov-interview-b2b.md": {
        "answer_first": "Антон Мельников (emg): «Вовлечение — не цель, а способ дойти до результата». Мерч на ивенте работает только в механике: квест=мерч, лид=мерч, UGC=мерч. Конверсия в лид/продажу в 3-5 раз выше при раздаче без механики — кейс для закупщиков.",
        "metrics": """| Показатель | Значение | Источник |
|---|---|---|
| Рост конверсии с механикой | 3-5x | [Sostav](https://www.sostav.ru/publication/anton-melnikov-emg-88824.html) |
| Типы механик | квест, UGC, нетворкинг, обучение | [Sostav](https://www.sostav.ru/publication/anton-melnikov-emg-88824.html) |
| Ключевой принцип | мерч = награда за действие | [Sostav](https://www.sostav.ru/publication/anton-melnikov-emg-88824.html) |"""
    },
    "2026-11-26-sostav-podmoskovie-creative-support-b2b.md": {
        "answer_first": "Подмосковье готовит поддержку креативных индустрий: возврат 50% НДФЛ с новых сотрудников на 12 месяцев, гранты, льготное кредитование. При ФОТ 10 млн руб./мес. экономия 7.8 млн руб./год — прямой кэшбэк на фонд оплаты труда для типографий и дизайн-студий.",
        "metrics": """| Показатель | Значение | Источник |
|---|---|---|
| Возврат НДФЛ | 50% (12 мес) | [Sostav](https://www.sostav.ru/publication/v-podmoskove-razrabotayut-novye-mery-podderzhki-kreativnykh-industrij-88902.html) |
| Экономия при ФОТ 10 млн/мес | 7.8 млн руб./год | [Sostav](https://www.sostav.ru/publication/v-podmoskove-razrabotayut-novye-mery-podderzhki-kreativnykh-industrij-88902.html) |
| Целевые ОКВЭД | 73.11, 74.10, 62.01+ | [Sostav](https://www.sostav.ru/publication/v-podmoskove-razrabotayut-novye-mery-podderzhki-kreativnykh-industrij-88902.html) |"""
    },
}

for filename, fix_data in specific_fixes.items():
    filepath = os.path.join(b2b_dir, filename)
    if not os.path.exists(filepath):
        print(f"NOT FOUND: {filename}")
        continue
    
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    original = content
    
    # Remove all em-dashes and en-dashes
    content = content.replace('\u2014', '-')
    content = content.replace('\u2013', '-')
    
    # Replace answer-first paragraph
    title_match = re.search(r'(^# .+\n\n)(.+?)(\n\n##)', content, re.MULTILINE | re.DOTALL)
    if title_match:
        before = title_match.group(1)
        old_para = title_match.group(2)
        after = title_match.group(3)
        new_para = fix_data["answer_first"]
        content = content.replace(before + old_para + after, before + new_para + after, 1)
    
    # Replace metrics table (find existing one and replace)
    # Look for the metrics table pattern
    metrics_pattern = r'## Ключевые метрики\n\n\| Показатель \| Значение \| Источник \|\n\|---\|---\|---\|.*?\|.*?\|.*?\|\n'
    new_metrics = "## Ключевые метрики\n\n" + fix_data["metrics"] + "\n\n"
    content = re.sub(metrics_pattern, new_metrics, content, flags=re.DOTALL)
    
    if content != original:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Fixed: {filename}")
    else:
        print(f"NO CHANGE: {filename}")

print("Done fixing last errors")