import glob
import os

for dir_path in ['brain/wiki/merch_news/articles', 'brain/wiki/merch_news/b2b']:
    for filepath in glob.glob(os.path.join(dir_path, '2026-12-03-*.md')):
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        # Replace en-dash with hyphen
        new_content = content.replace('\u2013', '-')
        if new_content != content:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(new_content)
            print(f'Fixed en-dashes in {filepath}')