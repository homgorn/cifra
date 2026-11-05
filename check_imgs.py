import re, io, sys
sys.stdout.reconfigure(encoding='utf-8')
html = io.open('landings/magnity-vinilovye/dist/index.html', encoding='utf-8').read()
for m in re.finditer(r'<img[^>]*src="([^"]*)"', html):
    print(m.group(1)[:100])