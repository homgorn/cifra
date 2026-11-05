import glob

out = []
for f in glob.glob('brain/wiki/merch_news/articles/2026-11-05-*.md') + glob.glob('brain/wiki/merch_news/b2b/2026-11-05-*.md'):
    with open(f, 'r', encoding='utf-8') as fp:
        content = fp.read()
    for i, ch in enumerate(content):
        if ch in '\u2013\u2014':
            line_num = content[:i].count('\n') + 1
            lines = content.split('\n')
            out.append(f'{f}: line {line_num}: {lines[line_num-1][:120]}')

with open('dash_report.txt', 'w', encoding='utf-8') as fp:
    fp.write('\n'.join(out))
print('Done, check dash_report.txt')