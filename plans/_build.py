# -*- coding: utf-8 -*-
"""지도안 한글(HWPX)·PDF 만들기.
python _build.py [지도안 id ...]   (id를 주지 않으면 모두 만들고 묶음 파일까지, zip만 주면 묶음 파일만)
원고는 _lessons.py(얼개)와 _more1~3.py(진행·자료), 활동지는 ws/_build.py의 SHEETS를 그대로 싣는다.
 성취기준 문구는 _standards.json(교육부 고시 제2022-33호 원문).
한글 2022를 자동화로 불러 쪽수를 재고 PDF로 저장한다. 사용자가 열어 둔 한글 창은 건드리지 않는다(따로 띄운 창만 쓴다)."""
import glob, html, json, os, re, shutil, sys, tempfile, time, zipfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(1, os.path.join(HERE, '..', 'ws'))
sys.path.insert(0, os.path.expanduser('~/.claude/skills/hangeul-gosu/engine'))
from _lessons import L
from gosu import Book
from hwpx import Cell
from lxml import html as LH
from PIL import Image
import importlib.util
_sp = importlib.util.spec_from_file_location('wsbuild', os.path.join(HERE, '..', 'ws', '_build.py'))
WS = importlib.util.module_from_spec(_sp)
_sp.loader.exec_module(WS)
SHEET = {x['fn']: x for x in WS.SHEETS}

STD = json.load(open(os.path.join(HERE, '_standards.json'), encoding='utf-8'))
SITE = 'https://kimju1416.github.io/tok-7days/'
INK, SUB, RED, SOFT, LINE = '#141414', '#5C574F', '#C4301A', '#F3F0E9', '#8E887C'
EL = {'S': '살펴보기', 'T': '따져 보기', 'O': '멈추기', 'P': '함께하기'}
LW, RW = 54.0, 126.0


def quote(x):
    """«»는 문서 엔진에서 이름표 표기라 큰따옴표로 바꾼다."""
    if isinstance(x, str):
        return x.replace('«', '“').replace('»', '”')
    if isinstance(x, dict):
        return {k: quote(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return type(x)(quote(v) for v in x)
    return x


def make(l, out, f1, part='all', wk=1.0, rs=(9.5, 150), bs=(9.5, 150)):
    """f1 = 첫 쪽의 (글자 크기, 줄 간격). part: 'one' 첫 쪽만, 'run' 수업 진행까지, 'body' 활동지 빼고, 'all' 모두. wk = 활동지 칸 높이 배율.
    rs = 수업 진행 표, bs = 활동 자료부터의 (글자 크기, 줄 간격)."""
    l = quote(l)
    b = Book(preset='plain', fonts=('함초롬돋움',) * 5, margins=(17, 15, 15, 15), page_number=True, running_head='')
    d = b.D
    d.title = f"수업 지도안: {l['title']}"
    ln = ('SOLID', 0.12, LINE)
    thick = ('SOLID', 0.5, INK)
    box = d.bf(l=ln, r=ln, t=ln, b=ln)
    head = d.bf(fill=SOFT, l=ln, r=ln, t=ln, b=ln)
    none = d.bf()
    F = '함초롬돋움'

    pad = [1.6]      # 표 칸의 위아래 여백(mm)

    def T(cols, rows, heights=None, margin=None):
        margin = margin or (2.4, 2.4, pad[0], pad[0])
        b.add(d.p_obj(d.table(cols, rows, heights, margin, grid=False), pp=d.pp(align='LEFT', line=100)))

    size, line = f1

    def P(t, left=0.0, ind=0.0, prev=0.0, bold=False, color=INK, sz=None, align='LEFT'):
        return d.p(t, pp=d.pp(align=align, line=line, left=left, indent=ind, prev=prev, keep_word=True), size=sz or size, color=color, bold=bold, font=F)

    def dot(t, prev=0.0):      # 가운뎃점 항목(내어쓰기)
        return P('· ' + t, left=2.6, ind=-2.6, prev=prev)

    def H(t, **k):
        return Cell([d.p(t, pp=d.pp(align='CENTER', line=120), size=10.5, bold=True, color=INK, font=F)], bfid=head, **k)

    def B(ps, **k):
        return Cell(ps, bfid=box, va='TOP', **k)

    # ── 제목 띠
    els = '  '.join(f'{c} {EL[c]}' for c in l['el'])
    top = d.bf(t=thick)
    bot = d.bf(b=thick)
    T([120, 60], [
        [Cell([d.p(f"STOP 도박예방교육 수업 지도안   {l['label']}", pp=d.pp(align='LEFT', line=120), size=9.5, color=SUB, font=F)], bfid=top),
         Cell([d.p(els, pp=d.pp(align='RIGHT', line=120), size=9.5, bold=True, color=RED, font=F)], bfid=top)],
        [Cell([d.p(l['title'], pp=d.pp(align='LEFT', line=120), size=19, bold=True, color=INK, font=F)], bfid=bot, cs=2)]],
      [7, 12], (0.5, 0.5, 1.0, 1.2))
    b.gap(1.6)
    lab = lambda t: Cell([d.p(t, pp=d.pp(align='CENTER', line=120), size=9, color=SUB, font=F)], bfid=head)
    blank = lambda: Cell('', bfid=box)
    T([16, 34, 16, 24, 16, 26, 20, 28], [[lab('일시'), blank(), lab('학급'), blank(), lab('장소'), blank(), lab('지도교사'), blank()]], [7], (1, 1, 1, 1))
    b.gap(1.6)

    # ── 두 단 본문
    comps = [('경제', '경제교육'), ('자기', '자기탐색'), ('진로', '진로교육'), ('사례', '사례탐색')]
    std = [P(f"**대상** {l['grade']}   **교과** {l['subj']}   **시간** {l['mins']}분" + ('(2차시)' if l['mins'] == 90 else ''))]
    std += [P(f'[{c}] {STD[c]}', left=2.6, ind=-2.6, color='#333333', sz=size - 0.5) for c in l['std']]
    if '창의적' in l['subj']:
        std.append(P('※ 창의적 체험활동에는 성취기준이 없어 이어지는 교과의 성취기준을 적었다.', color=SUB, sz=size - 1))
    flow = []
    for n, steps in l['plan']:
        if n:
            flow.append(P(n, bold=True, color=RED, prev=1.6 if flow else 0, sz=size + 0.5))
        for i, (t, m, acts) in enumerate(steps):
            flow.append(P(f'**{t}** ({m}분)', prev=1.0 if (i or n) else 0))
            flow += [P('- ' + a, left=5.2, ind=-2.6) for a in acts]
    left = [dot(g, prev=0.6 if i else 0) for i, g in enumerate(l['goal'])]
    left += [P('핵심역량', bold=True, prev=3.2)]
    left += [P(('■ ' if k in l['comp'] else '□ ') + n, left=1) for k, n in comps]
    left += [P('준비물', bold=True, prev=3.2), P(l['prep'], left=1)]
    left += [P('바로 열기', bold=True, prev=3.2)]
    for n, u in l['links']:
        url = u if u.startswith('http') else SITE + u
        left.append(f'<hp:p id="{d._next_pid()}" paraPrIDRef="{d.pp(align="LEFT", line=line, left=1, keep_word=True)}" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0">'
                    + d.link_runs(n, url, size=size, color='#1F4E9E') + '</hp:p>')
    T([LW, RW], [
        [H('수업 의도'), H('대상 및 관련 교과')],
        [B([P(l['why'])]), B(std)],
        [H('학습 목표'), H('수업 흐름')],
        [B(left), B(flow)],
        [H('수업 TIP', cs=2)],
        [B([dot(t, prev=0.4 if i else 0) for i, t in enumerate(l['tip'])], cs=2)]], [7, 20, 7, 60, 7, 14])

    if part == 'one':
        b.save(out)
        return wipe(out)

    # ── 2쪽부터
    size, line = rs

    def big(t, pb=False):
        b.add(d.p(t, pp=d.pp(align='LEFT', line=120, prev=0 if pb else 6, nxt=1.4, keep_next=True), page_break=pb, size=14, bold=True, color=INK, font=F))

    def sub(t):
        b.add(d.p(t, pp=d.pp(align='LEFT', line=130, prev=3.6, nxt=1.0, keep_next=True), size=10.5, bold=True, color=INK, font=F))

    def TF(cols, rows, heights=None, margin=(2.0, 2.0, 1.3, 1.3), head_row=True):      # 쪽을 넘기면 나뉘는 표
        b.add(d.p_obj(d.table(cols, rows, heights, margin, grid=False, flow=True, repeat_header=head_row), pp=d.pp(align='LEFT', line=100)))
        b.gap(2.4)

    def C(t, center=False, bold=False, fill=None, **k):
        ps = [P(x, bold=bold, align='CENTER' if center else 'LEFT') for x in (t if isinstance(t, list) else [t])]
        return Cell(ps, bfid=fill or box, **k)

    def HH(t, **k):
        return Cell([d.p(t, pp=d.pp(align='CENTER', line=125), size=9.5, bold=True, color=INK, font=F)], bfid=head, **k)

    # ── 수업 진행
    big('수업 진행', pb=True)
    run = iter(l['run'])
    d.tail_glue = False      # 좁은 칸에서는 줄 끝 낱말 묶기를 끈다(줄이 일찍 끊긴다)
    rows = [[HH('단계'), HH('교사의 말과 활동'), HH('학생의 반응과 활동'), HH('자료·유의점')]]
    for n, steps in l['plan']:
        if n:
            rows.append([Cell([P(n, bold=True, color=RED)], bfid=head, cs=4)])
        for t, m, _ in steps:
            te, st, no = next(run)
            g = re.search(r' \(([STOP·]+)\)$', t)
            h1, _, h2 = (t[:g.start()] if g else t).partition('. ')
            nm = [P(h1, bold=True, align='CENTER')] + ([P(h2, align='CENTER', sz=9)] if h2 else []) + ([P(g.group(1), align='CENTER', bold=True, color=RED, prev=.4)] if g else []) + [P(f'{m}분', align='CENTER', color=SUB, prev=.6)]
            rows.append([Cell(nm, bfid=box, va='TOP')] + [Cell([dot(x, prev=.7 if i else 0) for i, x in enumerate(c)], bfid=box, va='TOP') for c in (te, st)]
                        + [Cell([P('·' + chr(160) + x, left=2.2, ind=-2.2, prev=.7 if i else 0, sz=9, color='#3A3A3A') for i, x in enumerate(no)], bfid=box, va='TOP')])
    TF([23, 82, 44, 31], rows)
    d.tail_glue = True
    if part == 'run':
        b.save(out)
        return wipe(out)
    size, line = bs
    if size <= 9:
        pad[0] = 1.0      # 몇 줄만 다음 쪽으로 넘어갈 때는 칸 여백도 줄인다

    # ── 활동 자료
    big('활동 자료')
    dash = ('DASH', 0.15, INK)
    cut = d.bf(l=dash, r=dash, t=dash, b=dash)
    for m in l['mat']:
        k = m[0]
        if k == 'img':
            cs, W2 = [], 180 / len(m[1])
            for f, cap in m[1]:
                path = os.path.join(HERE, '..', f)
                w0, h0 = Image.open(path).size
                w = min(W2 - 8, 104, (62 if h0 > w0 else 56 if size > 9 else 40) * w0 / h0)
                cs.append(Cell([d.p_obj(d.pic(path, w, alt=cap), pp=d.pp(align='CENTER', line=100)), P(cap, align='CENTER', sz=8.5, color=SUB, prev=.8)], bfid=none, va='BOTTOM'))
            T([W2] * len(cs), [cs], margin=(1, 1, .6, .6))
        elif k == 'box':
            sub(m[1])
            k2 = dict(head_row=False) if len(''.join(m[2])) > 700 else {}
            (TF if k2 else T)([180], [[Cell([P(x, prev=.8 if i else 0) for i, x in enumerate(m[2])], bfid=head)]], margin=(3.2, 3.2, 2.2, 2.2), **k2)
        elif k == 'board':
            sub(m[1])
            T([180], [[Cell([P(x, prev=.8 if i else 0, bold=True, sz=10.5) for i, x in enumerate(m[2])], bfid=d.bf(l=thick, r=thick, t=thick, b=thick))]], margin=(4, 4, 2.6, 2.6))
        elif k == 'code':
            sub(m[1])
            T([180], [[Cell([d.p(x.replace(' ', chr(160)) or chr(160), pp=d.pp(align='LEFT', line=128), size=9, color=INK, font='굴림체') for x in m[2]], bfid=head)]], margin=(4, 4, 2, 2))
        elif k == 'tbl':
            sub(m[1])
            tot = sum(m[4])
            mx = [max(len(r[i]) for r in m[3]) for i in range(len(m[2]))]
            mid = [n < (26 if i == 0 else 13) for i, n in enumerate(mx)]      # 가운데 정렬은 칸마다가 아니라 열마다 정한다
            (TF if len(m[3]) > 9 else T)([180 * x / tot for x in m[4]], [[HH(x) for x in m[2]]] + [[C(x, center=mid[i], bold=(i == 0 and mx[0] < 26)) for i, x in enumerate(r)] for r in m[3]])
        elif k == 'cards':
            sub(m[1])
            cs = [Cell([P(n, bold=True), P(t, prev=.6)], bfid=cut, va='TOP') for n, t in m[2]]
            if len(cs) % 2:
                cs.append(Cell('', bfid=none))
            T([90, 90], [cs[i:i + 2] for i in range(0, len(cs), 2)], margin=(3, 3, 2, 2))
        else:
            raise SystemExit('모르는 자료: ' + k)

    # ── 지도 도움
    big('답과 평가, 지도 도움')
    sub('답과 예시')
    T([40, 140], [[C(k, center=True, bold=True, fill=head), C(v)] for k, v in l['ref']])
    sub('관찰 평가')
    T([30, 50, 50, 50], [[HH('평가 내용'), HH('잘함'), HH('보통'), HH('더 도움이 필요함')]] + [[C(r[0], center=True, bold=True, fill=head)] + [C(x) for x in r[1:]] for r in l['rub']])
    sub('이럴 때는 이렇게')
    T([62, 118], [[C(q, bold=True, fill=head), C(a)] for q, a in l['faq']])
    sub('시간과 수준 맞추기')
    T([40, 140], [[C(q, center=True, bold=True, fill=head), C(a)] for q, a in l['adj']])
    sub('활동 기록 예시')
    T([180], [[Cell([P(l['rec']), P('※ 예시 문장이다. 학생을 실제로 관찰한 내용으로 고쳐 쓴다.', sz=8.5, color=SUB, prev=.8)], bfid=box)]], margin=(3, 3, 2, 2))
    sub('이 수업에서 지킬 것')
    T([180], [[B([dot('도박을 해 보았는지 묻거나 경험을 발표시키지 않는다. 활동지는 이름을 걸고 돌려 읽지 않는다.'),
                  dot('돈, 칩, 간식을 걸지 않는다. 실제 도박 사이트의 이름이나 주소를 보여 주지 않는다.'),
                  dot('특정 학생이나 집안을 떠올리게 하는 말, “중독자” 같은 낙인 말을 쓰지 않는다.'),
                  dot('걱정되는 학생이 보이면 수업 뒤 따로 만나고 상담 선생님과 잇는다.')])]])
    sub('도움 받는 곳')
    T([180], [[B([dot('**1336** 도박 문제 상담(매일 오전 9시~밤 10시)    **1388** 청소년 상담(24시간)    **1332** 대리입금과 불법 빚 독촉'),
                  dot('학교에서는 담임, 상담, 보건 선생님')])]])
    law = ' 법 조문은 국가법령정보센터(law.go.kr)에서 수업 전에 한 번 더 확인한다.' if l['id'] in ('g2-2', 's-social', 's-pe') else ''
    stat = ' 통계: 한국도박문제예방치유원(2025), 2025년 청소년 도박 실태조사 결과보고서.' if '%' in str(l['run']) and '실태조사' in str(l['run']) else ''
    b.add(d.p(f"참고: 경상북도교육청(2025), 도박예방교육 공모사업 수업개선사례집. 지도안의 짜임과 {l['src']}에서 착안하여 새로 구성함.{stat} "
              '성취기준: 교육부 고시 제2022-33호.' + law, pp=d.pp(align='LEFT', line=135, prev=3.4, keep_word=True), size=8, color=SUB, font=F))
    b.add(d.p('수업 슬라이드와 활동지: kimju1416.github.io/tok-7days/archive.html', pp=d.pp(align='LEFT', line=135), size=8, color=SUB, font=F))
    if part == 'body':
        b.save(out)
        return wipe(out)

    # ── 학생 활동지(사이트의 활동지와 같은 내용)
    s = SHEET[l['id']]
    size, line = 10, 150

    def tx(e):          # 활동지 HTML 한 조각 → 문단 글 목록
        t = LH.tostring(e, encoding='unicode', with_tail=False)
        t = re.sub(r'^<[^>]+>|</[a-z]+>\s*$', '', t)
        t = re.sub(r'<br\s*/?>', '\n', t)
        t = re.sub(r'</?b>', '**', t).replace('&emsp;', '    ').replace('&ensp;', '  ').replace('\u2003', '    ').replace('\u2002', '  ')
        t = html.unescape(re.sub(r'<[^>]+>', '', t))
        return [quote(x) for x in t.split('\n')]

    for pg, tasks in enumerate(s['pages']):
        rh, ah = WS.ROWS.get(f"{l['id']}-{pg + 1}", (9, 0))
        if pg == 0:
            b.add(d.p(f"학생 활동지   {s['grade']} {s['subj']}", pp=d.pp(align='LEFT', line=120, nxt=.6), page_break=True, size=9, color=SUB, font=F))
            b.add(d.p(quote(s['title']), pp=d.pp(align='LEFT', line=120, nxt=1.6), size=17, bold=True, color=INK, font=F))
            T([14, 24, 14, 24, 14, 24, 16, 50], [[y for n in ('학년', '반', '번호', '이름') for y in (lab(n), blank())]], [7.5], (1, 1, 1, 1))
            b.add(P('**오늘의 목표**  ' + quote(s['goal']), prev=1.8))
        for ti, tk in enumerate(tasks):
            el = LH.fromstring(tk)
            th = el.find_class('th')[0]
            no, nm = th.find_class('no')[0].text_content(), th.find('b').text_content()
            tm = ''.join(x.text_content() for x in th.find_class('time'))
            top2 = d.bf(b=('SOLID', .3, INK))
            if pg and ti == 0:
                b.add(d.p('', pp=d.pp(align='LEFT', line=100), page_break=True, size=1, font=F))
            else:
                b.gap(2.6)
            T([150, 30], [[Cell([P(f'**[{no}]** **{quote(nm)}**', sz=11)], bfid=top2), Cell([P(tm, align='RIGHT', sz=9, color=SUB)], bfid=top2)]], margin=(.4, .4, .6, .8))
            b.gap(1)
            for x in el.iterchildren():
                cl = x.get('class', '')
                if cl == 'th':
                    continue
                if x.tag == 'p':
                    sm = x.find('small') is not None
                    for t in tx(x):
                        b.add(P(t, sz=8.5 if sm else None, color=SUB if sm else INK, prev=.4))
                elif cl == 'box':
                    T([180], [[Cell([P(t) for t in tx(x)], bfid=box)]], margin=(3, 3, 1.8, 1.8))
                    b.gap(1)
                elif x.tag == 'table':
                    hd = [h.text_content() for h in x.find('thead').iter('th')]
                    co = [float(re.search(r'([\d.]+)%', c.get('style')).group(1)) for c in x.iter('col')]
                    chk = 'check' in cl
                    if chk:
                        co = [76, 8, 8, 8]
                    if not co:
                        co = [100 / len(hd)] * len(hd)
                    k = 180 / sum(co)
                    body = [[Cell([P(t, align='LEFT' if chk and i == 0 else 'CENTER') for t in tx(c)], bfid=box) for i, c in enumerate(r.iter('td'))] for r in x.find('tbody').iter('tr')]
                    T([c * k for c in co], [[HH(quote(h)) for h in hd]] + body, [6] + [5.5 if chk else min(rh * wk, max(rh, 22))] * len(body), (1.4, 1.4, .7, .7))
                    b.gap(1.4)
                elif x.tag == 'article':
                    b.add(P(f"**{x.find_class('num')[0].text_content()}** " + ' '.join(tx(x.find_class('ask')[0])), left=5, ind=-5, prev=.8))
                    ar = x.find_class('answer-area')[0]
                    mm_ = (float(re.search(r'(\d+)mm \+', ar.get('style')).group(1)) + ah) * wk
                    b.gap(.8)
                    if 'lines' in ar.get('class'):
                        n = max(1, round(mm_ / 8))
                        rule = lambda i: d.bf(l=ln, r=ln, t=ln if i == 0 else None, b=ln if i == n - 1 else ('DOT', .12, LINE))
                        T([180], [[Cell('', bfid=rule(i))] for i in range(n)], [mm_ / n] * n, (1, 1, .3, .3))
                    else:
                        T([180], [[Cell('', bfid=box)]], [mm_], (1, 1, .3, .3))
                    b.gap(1)
                else:
                    raise SystemExit(f'모르는 활동지 조각: {x.tag} {cl}')
    b.save(out)
    wipe(out)


def wipe(out):
    for x in glob.glob(glob.escape(out) + '.*.json'):
        os.remove(x)


STEPS = [(11, 180), (11, 170), (11, 160), (10.5, 170), (10.5, 160), (10, 170), (10, 160), (10, 150), (9.5, 160), (9.5, 150), (9.5, 142), (9, 150), (9, 142), (9, 134), (8.5, 140), (8.5, 132)]


def main(ids):
    import win32com.client as w
    h = w.DispatchEx('HWPFrame.HwpObject')
    h.RegisterModule('FilePathCheckDLL', 'FilePathCheckerModule')
    try:
        h.SetMessageBoxMode(0x00011011)
    except Exception:
        pass
    W = tempfile.mkdtemp(prefix='plans-')      # 한글 자동화는 임시 폴더 밖의 파일을 열 때 접근 확인 창을 띄우므로 여기서 만들고 완성본만 옮긴다
    tmp = os.path.join(W, '_tmp.hwpx')

    def pages(l, *a, **k):
        make(l, tmp, *a, **k)
        if not h.Open(tmp, 'HWPX', 'forceopen:true'):
            raise SystemExit('한글이 열지 못함: ' + l['id'])
        n = h.PageCount
        h.Clear(1)
        return n

    try:
        for l in L:
            if ids and l['id'] not in ids:
                continue
            f1 = next((f for f in STEPS if pages(l, f, 'one') == 1), None)      # 첫 쪽이 한 쪽에 드는 가장 큰 글자
            if not f1:
                print('!! 1쪽 넘침', l['id']); f1 = STEPS[-1]
            rs = next((x for x in ((9.5, 150), (9.5, 142), (9.3, 138), (9, 136), (8.8, 132)) if pages(l, f1, 'run', rs=x) == 2), None)      # 수업 진행이 한 쪽에 들면 그렇게
            if not rs:
                print('   진행 두 쪽', l['id']); rs = (9.5, 150)
            opt = [(x, pages(l, f1, 'body', rs=rs, bs=x)) for x in ((9.5, 150), (9.5, 142), (9.3, 138), (9.2, 132), (9, 132))]
            bs, body = min(opt, key=lambda x: x[1])
            want, sty = len(SHEET[l['id']]['pages']), dict(rs=rs, bs=bs)
            wk = next((k for k in (1.3, 1.15, 1.0, .9, .8, .7, .6) if pages(l, f1, 'all', k, **sty) == body + want), None)      # 활동지가 제 쪽수에 드는 칸 높이
            if not wk:
                print('!! 활동지 넘침', l['id']); wk = .6
            out = os.path.join(W, l['id'])
            make(l, out + '.hwpx', f1, 'all', wk, **sty)
            assert h.Open(out + '.hwpx', 'HWPX', 'forceopen:true')
            n = h.PageCount
            h.SaveAs(out + '.pdf', 'PDF', '')
            h.Clear(1)
            for ext in ('.hwpx', '.pdf'):
                for t in range(6):      # 백신 등이 잠깐 잡고 있으면 조금 뒤 다시
                    try:
                        shutil.copyfile(out + ext, os.path.join(HERE, l['id'] + ext))
                        break
                    except OSError:
                        if t == 5:
                            raise
                        time.sleep(2)
            print(l['id'], n, f'쪽(활동지 {want})', f1, rs, bs, wk, os.path.getsize(out + '.pdf') // 1024, 'KB', flush=True)
    finally:
        h.Quit()
        shutil.rmtree(W, ignore_errors=True)


def pack():
    """한꺼번에 받는 묶음."""
    for ext in ('hwpx', 'pdf'):
        with zipfile.ZipFile(os.path.join(HERE, f'all-{ext}.zip'), 'w', zipfile.ZIP_DEFLATED) as z:
            for i, l in enumerate(L, 1):
                z.write(os.path.join(HERE, f"{l['id']}.{ext}"), f"{i:02d}_{l['file']}.{ext}")


if __name__ == '__main__':
    if sys.argv[1:] != ['zip']:
        main(sys.argv[1:])
    if not sys.argv[1:] or sys.argv[1:] == ['zip']:
        pack()
