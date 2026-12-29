from pathlib import Path
import json
root=Path(__file__).parent
template=(root/'src/index.template.html').read_text(encoding='utf-8')
data=json.loads((root/'data/content.json').read_text(encoding='utf-8'))
categories={'evaluation','library','policy','innovation','service','guide'}
assert len({e['id'] for e in data})==len(data)
assert all(e['category'] in categories and e['title'] and e['sections'] for e in data)
payload=json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
for a,b in [('/* INLINE_CSS */',(root/'src/style.css').read_text()),('/* INLINE_DATA */',payload),('/* INLINE_JS */',(root/'src/app.js').read_text())]:
    assert template.count(a)==1
    template=template.replace(a,b,1)
(root/'public').mkdir(exist_ok=True)
(root/'public/index.html').write_text(template,encoding='utf-8')
print(f'Built {len(data)} entries -> public/index.html')
