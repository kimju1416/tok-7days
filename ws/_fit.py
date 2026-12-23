# -*- coding: utf-8 -*-
"""활동지 쪽을 인쇄 화면으로 재어 넘침을 알리고, 남는 자리를 쓰는 칸 높이로 나누어 _rows.json에 적는다.
python ws/_fit.py        재고 적은 뒤 다시 만든다
python ws/_fit.py check  재기만 한다"""
import json, os, subprocess, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, '_rows.json')
J = '''()=>[...document.querySelectorAll('.sheet:not(.answer-key)')].map(s=>{const f=s.querySelector('.foot').getBoundingClientRect(),c=s.querySelector('.cols'),cr=c.getBoundingClientRect();let m=0,w=0;
c.querySelectorAll('*').forEach(e=>{const b=e.getBoundingClientRect();if(b.height){m=Math.max(m,b.bottom);if(b.right>cr.right+3)w++}});
const k=25.4/96,cap=parseFloat(getComputedStyle(c).height);
return {left:(cr.top+Math.max(cap,f.top-cr.top)-m)*k,wide:w,gap:(f.top-m)*k,rows:[...s.querySelectorAll('.fill tbody tr')].length,ans:s.querySelectorAll('.answer-area').length}})'''


def measure():
    sys.path.insert(0, HERE)
    import _build
    res = {}
    with sync_playwright() as p:
        b = p.chromium.launch(channel='chrome')
        pg = b.new_page(viewport={'width': 900, 'height': 1200})
        for s in _build.SHEETS:
            pg.emulate_media(media='print')
            pg.goto(Path(HERE, s['fn'] + '.html').as_uri())
            pg.evaluate('document.fonts.ready')
            pg.wait_for_timeout(250)
            for i, x in enumerate(pg.evaluate(J)):
                res['%s-%d' % (s['fn'], i + 1)] = x
        b.close()
    return res


def build():
    subprocess.run([sys.executable, os.path.join(HERE, '_build.py')], check=True)


if __name__ == '__main__':
    if sys.argv[1:] != ['check']:
        if os.path.exists(R):
            os.remove(R)
        build()
        rows = {}
        for k, x in measure().items():
            free = x['gap'] - 12            # 아래에 남길 여유
            if x['wide'] or free < 3 or k.startswith('survey'):
                continue
            rh = min(9 + free / max(x['rows'], 1), 24) if x['rows'] else 9
            free -= (rh - 9) * x['rows']
            ah = min(int(free / x['ans'] // 8) * 8, 48) if x['ans'] else 0
            rows[k] = (round(rh - .05, 1), ah)
        json.dump(rows, open(R, 'w', encoding='utf-8'), indent=0)
        build()
    bad = 0
    for k, x in measure().items():
        ng = x['wide'] or x['gap'] < 0
        bad += bool(ng)
        print('!!' if ng else '  ', k, '남는 높이 %.0fmm' % x['gap'], '옆으로 넘침 %d' % x['wide'] if x['wide'] else '')
    print('넘친 쪽', bad)
