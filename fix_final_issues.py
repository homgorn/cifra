import os
import glob
import re

b2b_dir = r"C:\susa ai\2026 cifra audit\brain\wiki\merch_news\b2b"

# Fix remaining R2 (answer-first < 40 words) and em-dashes in tables
for filepath in glob.glob(os.path.join(b2b_dir, "2026-11-26-*.md")):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    original = content
    
    # Fix em-dashes in tables (they appear in metric values like "30-50%")
    content = content.replace('\u2014', '-')
    content = content.replace('\u2013', '-')
    
    # Fix R2: extend answer-first paragraph for specific files
    fixes_r2 = {
        "2026-11-26-advertology-red-media-awards-b2b.md": 
            "Телекомпания «Ред Медиа» завоевала 7 наград премии «МедиаБренд» 2026 года, из них 5 первых мест в номинациях лучший промо-ролик, навигация и имиджевая кампания канала — это подтверждает эффективность инхаус-промо для удержания аудитории.",
        "2026-11-26-medium-packaging-machine-supplier-b2b.md": 
            "Выбор поставщика упаковочного оборудования: не только цена станка, а TCO за 5 лет (расходники, сервис, запчасти, обучение, простои) — дешевый станок без сервиса в регионе означает простой недель и потери миллионов.",
        "2026-11-26-ppai-promowire-b2b.md": 
            "PromoWire 11/19-11/23: еженедельный дайджест PPAI — новые записи в PPAI 100, M&A поставщиков, тарифы Section 301, декор-технологии. Формат: заголовок + 2-3 строки сути + ссылка. Чтение займёт 5 минут и даст полную картину недели.",
        "2026-11-26-retail-corporate-party-gifts-b2b.md": 
            "Опрос Retail.ru: 33% россиян пойдут на новогодний корпоратив, 48% купят подарки коллегам, средний чек 1500-3000 руб. Пик закупок 15-25 декабря. Топ категории: сладости/чай/кофе 30%, косметика 25%, гаджеты 20% — данные для планирования тиражей.",
        "2026-11-26-sostav-melnikov-interview-b2b.md": 
            "Антон Мельников (emg): «Вовлечение — не цель, а способ дойти до результата». Мерч на ивенте работает только в механике: квест=мерч, лид=мерч, UGC=мерч. Конверсия в лид/продажу в 3-5 раз выше при раздаче без механики — кейс для закупщиков.",
        "2026-11-26-sostav-podmoskovie-creative-support-b2b.md": 
            "Подмосковье готовит поддержку креативных индустрий: возврат 50% НДФЛ с новых сотрудников на 12 месяцев, гранты, льготное кредитование. При ФОТ 10 млн руб./мес. экономия 7.8 млн руб./год — прямой кэшбэк на фонд оплаты труда для типографий и дизайн-студий.",
    }
    
    filename = os.path.basename(filepath)
    if filename in fixes_r2:
        title_match = re.search(r'(^# .+\n\n)(.+?)(\n\n##)', content, re.MULTILINE | re.DOTALL)
        if title_match:
            before = title_match.group(1)
            old_para = title_match.group(2)
            after = title_match.group(3)
            new_para = fixes_r2[filename]
            content = content.replace(before + old_para + after, before + new_para + after, 1)
    
    if content != original:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Fixed: {filename}")

print("Done fixing final issues")