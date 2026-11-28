import os
import glob
import re

b2b_dir = r"C:\susa ai\2026 cifra audit\brain\wiki\merch_news\b2b"
geo_dir = r"C:\susa ai\2026 cifra audit\brain\wiki\merch_news\articles"

# Fix confidence to 8/10 for all new B2B files
for filepath in glob.glob(os.path.join(b2b_dir, "2026-11-26-*.md")):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    original = content
    # Fix confidence
    content = re.sub(r'confidence:\s*7/10', 'confidence: 8/10', content)
    
    if content != original:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Fixed confidence: {os.path.basename(filepath)}")

# Fix confidence for Точка Банк GEO article
geo_file = os.path.join(geo_dir, "2026-11-26-tochka-bank-shlangbaum-khlebzavod.md")
if os.path.exists(geo_file):
    with open(geo_file, 'r', encoding='utf-8') as f:
        content = f.read()
    content = re.sub(r'confidence:\s*7/10', 'confidence: 8/10', content)
    with open(geo_file, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Fixed confidence: {os.path.basename(geo_file)}")

print("Done fixing confidence")