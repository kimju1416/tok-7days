# -*- coding: utf-8 -*-
"""archive.html의 수업안 부분을 지도안 원고(_lessons.py)에서 다시 만든다. 여러 번 돌려도 같은 결과가 나온다.
python plans/_site.py
_extra.json: 교과별 «게임»·«AI» 활동처럼 지도안 파일에는 없고 사이트에만 있는 줄."""
import hashlib, html, io, json, os, re, sys
import fitz
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from _lessons import L
P = os.path.join(HERE, '..', 'archive.html')
STD = json.load(open(os.path.join(HERE, '_standards.json'), encoding='utf-8'))
EX = json.load(open(os.path.join(HERE, '_extra.json'), encoding='utf-8'))
COMP = [('경제', '경제교육'), ('자기', '자기탐색'), ('진로', '진로교육'), ('사례', '사례탐색')]
BY = {l['id']: l for l in L}
e = lambda t: html.escape(t, quote=False)
ul = lambda xs: '<ul>' + ''.join(f'<li>{x}</li>' for x in xs) + '</ul>'


def down(l, pre=''):
    n = html.escape(l['file'])
    return (f'<a class="btn inv sm" href="plans/{l["id"]}.pdf" data-view="{l["id"]}">{pre}미리보기</a> '
            f'<a class="btn sm" href="plans/{l["id"]}.hwpx" download="{n}.hwpx">{pre}한글</a> '
            f'<a class="btn sm" href="plans/{l["id"]}.pdf" download="{n}.pdf">{pre}PDF</a>')


def pages():
    """미리보기에 쓸 쪽 그림(plans/pv/차시-쪽.webp)과 쪽 안의 연결 자리. PDF가 바뀐 편만 다시 그린다."""
    d = os.path.join(HERE, 'pv')
    os.makedirs(d, exist_ok=True)
    j = os.path.join(d, 'pages.json')
    old = json.load(open(j, encoding='utf-8')) if os.path.exists(j) else {}
    new = {}
    for l in L:
        i, raw = l['id'], open(os.path.join(HERE, l['id'] + '.pdf'), 'rb').read()
        h = hashlib.md5(raw).hexdigest()[:8]
        if old.get(i, {}).get('h') == h and all(os.path.exists(os.path.join(d, f'{i}-{k}.webp')) for k in range(1, old[i]['n'] + 1)):
            new[i] = old[i]
        else:
            doc, ks = fitz.open(stream=raw, filetype='pdf'), []
            for k in range(1, 30):
                f = os.path.join(d, f'{i}-{k}.webp')
                if k > len(doc):
                    if os.path.exists(f):
                        os.remove(f)
                    continue
                pg = doc[k - 1]
                w, t = pg.rect.width, pg.rect.height
                x = pg.get_pixmap(matrix=fitz.Matrix(1240 / w, 1240 / w))
                Image.frombytes('RGB', (x.width, x.height), x.samples).save(f, 'webp', quality=78, method=4)
                for a in pg.get_links():
                    if a.get('uri'):
                        b = a['from']
                        ks.append([k] + [round(v * 100, 2) for v in (b.x0 / w, b.y0 / t, b.width / w, b.height / t)] + [a['uri']])
            new[i] = {'h': h, 'n': len(doc), 'k': ks}
        new[i]['t'], new[i]['f'] = f"{l['label']} · {l['title']}", l['file']
    json.dump(new, open(j, 'w', encoding='utf-8'), ensure_ascii=False)
    return new


def talk(steps, run):
    """단계마다 교사의 말과 학생의 반응(누르면 펼쳐진다)."""
    b = ''
    for t, m, _ in steps:
        te, st, no = next(run)
        b += (f'<p class="st"><b>{e(t)}</b> <i>{m}분</i></p><div class="ts"><div><b>교사</b>{ul(map(e, te))}</div><div><b>학생</b>{ul(map(e, st))}'
              + (''.join(f'<small>{e(x)}</small>' for x in no) if no else '') + '</div></div>')
    return f'<details class="tk"><summary>교사의 말과 학생의 반응 펼치기</summary>{b}</details>'


def lesson(l):
    r = [('지도안', down(l, '지도안 ')), ('수업 의도', e(l['why'])), ('학습 목표', ul(map(e, l['goal'])))]
    r.append(('성취기준', ul(f'[{c}] {e(STD[c])}' for c in l['std'])
              + ('<small>창의적 체험활동에는 성취기준이 없어 이어지는 교과의 성취기준을 적었습니다.</small>' if '창의적' in l['subj'] else '')))
    r.append(('핵심역량', ' · '.join(n for k, n in COMP if k in l['comp'])))
    r.append(('준비물', e(l['prep'])))
    run = iter(l['run'])
    for n, steps in l['plan']:
        head, _, name = n.partition('. ')
        body = (f'<b>{e(name)}</b>' if name else '') + ''.join(f'<p class="st"><b>{e(t)}</b> <i>{m}분</i></p>' + ul(map(e, a)) for t, m, a in steps)
        r.append((head or '수업 흐름', body + talk(steps, run)))
    r.append(('수업 TIP', ul(map(e, l['tip']))))
    r.append(('발문', ul(f'{e(q)}<small>{e(a)}</small>' for q, a in l['ask'])))
    r.append(('답과 예시', ul(f'<b>{e(k)}</b> {e(v)}' for k, v in l['ref'])))
    r.append(('평가', ul(f'<b>{e(x[0])}</b> {e(x[1])}' for x in l['rub'])))
    r.append(('이럴 때는', ul(f'<b>{e(q)}</b><small>{e(a)}</small>' for q, a in l['faq'])))
    r.append(('시간·수준', ul(f'<b>{e(q)}</b> {e(a)}' for q, a in l['adj'])))
    r += [(k, v) for k, v in EX.get(l['id'], [])]
    link = lambda n, u: f'<a class="btn {"inv " if "슬라이드" in n else ""}sm" href="{u.replace("archive.html#", "#")}">{e(n)}</a>'
    r.append(('수업 자료', ' '.join(link(n, u) for n, u in l['links'])))
    dl = ''.join(f'<dt>{k}</dt><dd>{v}</dd>' for k, v in r)
    span = '·'.join(l['el']) + (' · 2차시' if l['mins'] == 90 else ' · 45분')
    if l['id'] in ('math', 's-math'):
        span += ' · 2학년 확률 단원 뒤'
    return f'  <details id="p-{l["id"]}">\n    <summary><b>{l["label"]}<small>{e(l["title"])}</small></b><span>{span}</span></summary>\n    <div class="in"><dl class="kv">{dl}</dl></div>\n  </details>\n'


def put(s, name, body):
    a, b = f'<!-- {name} 시작: plans/_site.py가 만듭니다 -->', f'<!-- {name} 끝 -->'
    i, j = s.index(a) + len(a), s.index(b)
    return s[:i] + '\n' + body + '  ' + s[j:]


s = open(P, encoding='utf-8').read()
one = [l for l in L if l['grp'] == '창체']
two = [l for l in L if l['grp'] == '심화']
three = [l for l in L if l['grp'] == '교과']
s = put(s, '차시별', '  <h4>창체 · 학년별 표준 프로그램 (연 2회, 회당 1차시)</h4>\n' + ''.join(map(lesson, one))
        + '\n  <h4>교과 심화 (정보 1, 수학 1, 음악 2차시)</h4>\n' + ''.join(map(lesson, two)))
s = put(s, '교과별', ''.join(map(lesson, three)))
# 10차시 꾸러미 표의 지도안 칸
for l in one + two:
    s, n = re.subn(rf'(<tr>(?:(?!</tr>).)*?<td class="e">(?:(?!</td>).)*</td>)(?:<td class="dn">(?:(?!</td>).)*</td>)?(<td><a class="btn inv sm" href="slides/{l["id"]}\.html">)',
                   lambda m: m.group(1) + f'<td class="dn">{down(l)}</td>' + m.group(2), s)
    assert n == 1, l['id']
s, n = re.subn(r'(?m)^var PV=.*$', lambda m: 'var PV=' + json.dumps(pages(), ensure_ascii=False, separators=(',', ':')) + ';', s)
assert n == 1
open(P, 'w', encoding='utf-8', newline='').write(s)
print('수업안', len(L), '종 반영')
