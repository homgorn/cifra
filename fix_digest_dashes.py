import os
import glob

digest_dir = r"C:\susa ai\2026 cifra audit\brain\wiki\merch_news\digests"

for filepath in glob.glob(os.path.join(digest_dir, "2026-11-2*.md")):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    original = content
    content = content.replace('\u2014', '-')  # em-dash
    content = content.replace('\u2013', '-')  # en-dash
    
    if content != original:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Fixed dashes: {os.path.basename(filepath)}")

print("Done fixing digest dashes")