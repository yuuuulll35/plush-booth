#!/usr/bin/env python3
import json
from pathlib import Path
from urllib.parse import quote
root = Path(__file__).resolve().parent.parent
src = root / 'src'
read = lambda n: (src / n).read_text(encoding='utf-8')
page = read('index.tpl.html')
words = {k: v for k, *v in (l.split('|') for l in read('words.txt').strip().split('\n'))}
parts = {'CSS': read('style.css').replace('crew.svg', 'data:image/svg+xml,' + quote((src / 'crew.svg').read_text(encoding='utf-8'), safe=" /:=<>.,-;'").replace('<', '%3C').replace('>', '%3E')), 'LANG': read('lang.js').replace('/*WORDS*/', json.dumps(words, ensure_ascii=False, separators=(',', ':'))), 'APP': read('app.js'), 'ICONS': read('icons.js'), 'DOLL': read('lights.js') + read('doll.js')}
for k, v in parts.items():
    assert page.count(f'/*{k}*/') == 1, k
    page = page.replace(f'/*{k}*/', v)
(root / 'index.html').write_text(page, encoding='utf-8')
(root / 'index.local.html').write_text(page.replace('https://cdn.jsdelivr.net/npm/three@0.160.0/', '/node_modules/three/'), encoding='utf-8')
print('built index.html', len(page) // 1024, 'KB')
