# -*- coding: utf-8 -*-
"""지도안 한글(HWPX)·PDF 만들기.
python _build.py [지도안 id ...]   (id를 주지 않으면 모두 만들고 묶음 파일까지, zip만 주면 묶음 파일만)
원고는 _lessons.py, 성취기준 문구는 _standards.json(교육부 고시 제2022-33호 원문).
한글 2022를 자동화로 불러 쪽수를 재고 PDF로 저장한다. 사용자가 열어 둔 한글 창은 건드리지 않는다(따로 띄운 창만 쓴다)."""
import glob, json, os, shutil, sys, tempfile, zipfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.expanduser('~/.claude/skills/hangeul-gosu/engine'))
from _lessons import L
from gosu import Book
from hwpx import Cell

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


def make(l, out, f1, f2):
    """f1, f2 = 1쪽·2쪽의 (글자 크기, 줄 간격)."""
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

    def T(cols, rows, heights=None, margin=(2.4, 2.4, 1.6, 1.6)):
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

    # ── 활동 자료
    size, line = f2
    b.add(d.p('활동 자료', pp=d.pp(align='LEFT', line=120, nxt=1.2), page_break=True, size=15, bold=True, color=INK, font=F))

    def sub(t):
        b.add(d.p(t, pp=d.pp(align='LEFT', line=130, prev=3.4, nxt=1.0, keep_next=True), size=11, bold=True, color=INK, font=F))

    sub('발문과 예상 반응')
    T([84, 96], [[H('발문'), H('예상 반응')]] + [[Cell([P(q)], bfid=box), Cell([P(a)], bfid=box)] for q, a in l['ask']])
    sub('답과 예시')
    T([44, 136], [[Cell([P(k, bold=True, align='CENTER')], bfid=head), Cell([P(v)], bfid=box)] for k, v in l['ref']])
    sub('관찰 평가')
    T([30, 50, 50, 50], [[H('평가 내용'), H('잘함'), H('보통'), H('더 도움이 필요함')]]
      + [[Cell([P(r[0], bold=True, align='CENTER')], bfid=head)] + [Cell([P(x)], bfid=box) for x in r[1:]] for r in l['rub']])
    sub('이 수업에서 지킬 것')
    T([180], [[B([dot('도박을 해 보았는지 묻거나 경험을 발표시키지 않는다. 활동지는 이름을 걸고 돌려 읽지 않는다.'),
                  dot('돈, 칩, 간식을 걸지 않는다. 실제 도박 사이트의 이름이나 주소를 보여 주지 않는다.'),
                  dot('특정 학생이나 집안을 떠올리게 하는 말, “중독자” 같은 낙인 말을 쓰지 않는다.'),
                  dot('걱정되는 학생이 보이면 수업 뒤 따로 만나고 상담 선생님과 잇는다.')])]])
    sub('도움 받는 곳')
    T([45, 45, 45, 45], [[H('1336'), H('1388'), H('1332'), H('학교')],
                         [Cell([P(x, align='CENTER')], bfid=box) for x in ('도박 문제 상담\n매일 오전 9시~밤 10시'.replace('\n', ', '), '청소년 상담, 24시간', '대리입금과 불법 빚 독촉', '담임·상담·보건 선생님')]])
    b.add(d.p(f"참고: 경상북도교육청(2025), 도박예방교육 공모사업 수업개선사례집. 지도안의 짜임과 {l['src']}에서 착안하여 새로 구성함. "
              '성취기준: 교육부 고시 제2022-33호.', pp=d.pp(align='LEFT', line=135, prev=3.4, keep_word=True), size=8, color=SUB, font=F))
    b.add(d.p('수업 슬라이드와 활동지: kimju1416.github.io/tok-7days/archive.html', pp=d.pp(align='LEFT', line=135), size=8, color=SUB, font=F))
    b.save(out)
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

    def pages(l, f1, f2):
        make(l, tmp, f1, f2)
        if not h.Open(tmp, 'HWPX', 'forceopen:true'):
            raise SystemExit('한글이 열지 못함: ' + l['id'])
        n = h.PageCount
        h.Clear(1)
        return n

    try:
        for l in L:
            if ids and l['id'] not in ids:
                continue
            f1 = next((f for f in STEPS if pages(l, f, (8, 120)) == 2), None)      # 첫 쪽이 한 쪽에 드는 가장 큰 글자
            if not f1:
                print('!! 1쪽 넘침', l['id']); f1 = STEPS[-1]
            f2 = next((f for f in STEPS if pages(l, f1, f) == 2), None)
            if not f2:
                print('!! 2쪽 넘침', l['id']); f2 = STEPS[-1]
            out = os.path.join(W, l['id'])
            make(l, out + '.hwpx', f1, f2)
            assert h.Open(out + '.hwpx', 'HWPX', 'forceopen:true')
            n = h.PageCount
            h.SaveAs(out + '.pdf', 'PDF', '')
            h.Clear(1)
            for ext in ('.hwpx', '.pdf'):
                shutil.copyfile(out + ext, os.path.join(HERE, l['id'] + ext))
            print(l['id'], n, '쪽', f1, f2, os.path.getsize(out + '.pdf') // 1024, 'KB', flush=True)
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
