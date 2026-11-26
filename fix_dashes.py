import re
from pathlib import Path

ROOT = Path(r"C:\susa ai\2026 cifra audit\brain\wiki\merch_news")

articles = list((ROOT / "articles").glob("2026-11-26-*.md"))
b2b = list((ROOT / "b2b").glob("2026-11-26-*.md"))
digests = list((ROOT / "digests").glob("2026-11-2*.md"))

all_files = articles + b2b + digests

def fix_dashes(text):
    # Replace common Russian patterns
    replacements = [
        ("— а", ", а"),
        ("— с", ", с"),
        ("— не", ", не"),
        ("— для", ", для"),
        ("— в", ", в"),
        ("— к", ", к"),
        ("— от", ", от"),
        ("— по", ", по"),
        ("— это", ": это"),
        ("— значит", ": значит"),
        ("— единственный", ": единственный"),
        ("— главный", ": главный"),
        ("— ключевой", ": ключевой"),
        ("— критический", ": критический"),
        ("— обязателен", ": обязателен"),
        ("— доступен", ": доступен"),
        ("— минимально", ": минимально"),
        ("— максимум", ": максимум"),
        ("— тираж", ": тираж"),
        ("— срок", ": срок"),
        ("— capex", ": capex"),
        ("— Capex", ": Capex"),
        ("— CAPEX", ": CAPEX"),
    ]
    for old, new in replacements:
        text = text.replace(old, new)
    
    # Handle remaining em-dashes line by line
    lines = text.split('\n')
    for i, line in enumerate(lines):
        if line.strip().startswith('|') or line.strip().startswith('```'):
            continue
        if '—' in line:
            # Replace em-dash surrounded by spaces with comma
            line = re.sub(r'\s—\s', ', ', line)
            line = re.sub(r'—\s', ', ', line)
            line = re.sub(r'\s—', ', ', line)
            # Replace any remaining em-dash
            line = line.replace('—', ', ')
            lines[i] = line
    
    text = '\n'.join(lines)
    
    # Fix en-dashes
    text = text.replace('–', '-')
    
    return text

for f in all_files:
    text = f.read_text(encoding='utf-8')
    original = text
    text = fix_dashes(text)
    if text != original:
        f.write_text(text, encoding='utf-8')
        print(f"Fixed: {f.name}")

print("Done")