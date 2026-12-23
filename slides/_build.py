# -*- coding: utf-8 -*-
# STOP 도박예방교육 수업용 슬라이드 10차시를 찍어 낸다.  쓰는 법: python slides/_build.py
import io, os, html

HERE = os.path.dirname(os.path.abspath(__file__))
EL = {'S': '살펴보기', 'T': '따져 보기', 'O': '멈추기', 'P': '함께하기'}
TTAK = 'https://kimju1416.github.io/ttak-hanpan/'

CSS = r'''
*{box-sizing:border-box;margin:0;padding:0}
:root{--bg:#FCFBF8;--ink:#141414;--sub:#6E6A63;--line:#DCD8CF;--soft:#F3F0E9;--red:#D9381E;--ok:#1D7A4D}
html,body{height:100%;background:#E9E5DC;font-family:'Pretendard Variable',Pretendard,-apple-system,'Malgun Gothic',sans-serif;color:var(--ink);overflow:hidden;-webkit-font-smoothing:antialiased}
#fit{position:fixed;left:0;top:0;right:0;bottom:52px;display:flex;align-items:center;justify-content:center}
#stage{width:1280px;height:720px;flex:none;position:relative;background:var(--bg);transform-origin:center center;overflow:hidden}
.s{position:absolute;inset:0;padding:96px 88px 72px;display:none;flex-direction:column;letter-spacing:-.02em;word-break:keep-all}
.s.on{display:flex}
.s::before{content:'';position:absolute;left:88px;right:88px;top:64px;border-top:2px solid var(--ink)}
.hd{position:absolute;left:88px;top:30px;font-size:17px;font-weight:700;display:flex;align-items:center;gap:10px}
.hd i{width:16px;height:16px;background:var(--red);clip-path:polygon(30% 0,70% 0,100% 30%,100% 70%,70% 100%,30% 100%,0 70%,0 30%)}
.pg{position:absolute;right:88px;top:30px;font-size:17px;font-weight:600;color:var(--sub);font-variant-numeric:tabular-nums}
.k{font-size:22px;font-weight:800;color:var(--red);margin-bottom:14px}
h1{font-size:84px;line-height:1.14;font-weight:800;letter-spacing:-.04em}
h2{font-size:52px;line-height:1.2;font-weight:800;letter-spacing:-.035em;margin-bottom:34px}
.sub{font-size:28px;color:var(--sub);margin-top:22px;line-height:1.45}
ul{list-style:none}
.pt li{font-size:33px;line-height:1.42;padding:16px 0;border-top:1px solid var(--line)}
.pt li:first-child{border-top:0;padding-top:0}
.pt li b{font-weight:800}
.pt li small{display:block;font-size:24px;color:var(--sub);margin-top:4px}
.cover{justify-content:flex-end}
.cover .stop{display:flex;gap:26px;margin-top:44px}
.cover .stop div{font-size:22px;font-weight:700;color:var(--line)}
.cover .stop div b{display:block;font-size:92px;line-height:1;font-weight:900;letter-spacing:-.05em;margin-bottom:6px}
.cover .stop div.a{color:var(--ink)}
.q{justify-content:center}
.q p.big{font-size:66px;line-height:1.24;font-weight:800;letter-spacing:-.04em}
.num{justify-content:center}
.num .n{font-size:230px;line-height:.95;font-weight:900;letter-spacing:-.06em}
.num .n small{font-size:76px;letter-spacing:-.03em;margin-left:8px}
.num .c{font-size:36px;line-height:1.4;font-weight:600;margin-top:26px;max-width:940px}
table{width:100%;border-collapse:collapse;border-top:2px solid var(--ink);font-size:28px}
th{text-align:left;font-size:20px;color:var(--sub);font-weight:700;padding:12px 16px 12px 0;border-bottom:1px solid var(--ink)}
td{padding:17px 16px 17px 0;border-bottom:1px solid var(--line);line-height:1.35;vertical-align:top}
td:first-child{font-weight:800}
td em{font-style:normal;color:var(--red);font-weight:800}
.act .tm{position:absolute;right:88px;bottom:66px;font:inherit;font-size:120px;font-weight:900;letter-spacing:-.05em;line-height:1;background:none;border:0;color:var(--ink);cursor:pointer;text-align:right;font-variant-numeric:tabular-nums}
.act .tm em{display:block;font-style:normal;font-size:18px;font-weight:700;letter-spacing:0;color:var(--sub);margin-top:8px}
.act .tm.run{color:var(--red)}.act .tm.end{color:var(--red)}
.act .tm small{font-size:40px;margin-left:4px}
.act ol{counter-reset:n;list-style:none;max-width:860px}
.act ol li{counter-increment:n;font-size:32px;line-height:1.4;padding:14px 0 14px 56px;position:relative;border-top:1px solid var(--line)}
.act ol li:first-child{border-top:0}
.act ol li::before{content:counter(n);position:absolute;left:0;top:12px;font-size:36px;font-weight:900}
.two{display:grid;grid-template-columns:1fr 1fr;gap:56px}
.two>div{border-top:2px solid var(--ink);padding-top:18px}
.two h3{font-size:26px;font-weight:800;margin-bottom:12px}
.two p{font-size:29px;line-height:1.45}
.say{font-size:46px;line-height:1.35;font-weight:800;letter-spacing:-.03em;padding:22px 0;border-top:1px solid var(--line)}
.say:first-of-type{border-top:0}
.say small{display:block;font-size:24px;font-weight:600;color:var(--sub);margin-top:4px}
.box{background:var(--soft);padding:26px 30px;font-size:30px;line-height:1.5;margin-bottom:26px}
.box b{display:block;font-size:19px;color:var(--sub);margin-bottom:8px}
.help{display:grid;grid-template-columns:repeat(3,1fr);gap:40px;margin-top:8px}
.help div{border-top:2px solid var(--ink);padding-top:16px}
.help b{display:block;font-size:92px;font-weight:900;letter-spacing:-.05em;line-height:1.05}
.help span{font-size:23px;color:var(--sub);line-height:1.4;display:block;margin-top:8px}
.go{display:inline-flex;align-items:center;height:60px;padding:0 28px;background:var(--ink);color:var(--bg);font-size:26px;font-weight:700;text-decoration:none;border-radius:2px;margin-top:30px;align-self:flex-start}
.go:hover{background:var(--red)}
.foot{margin-top:auto;font-size:22px;color:var(--sub)}
@keyframes in{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
.s.on>*:not(.hd):not(.pg){animation:in .32s ease-out both}
.hid{visibility:hidden}.hid.shown{visibility:visible;animation:in .3s ease-out both}
@media(prefers-reduced-motion:reduce){.s.on>*,.hid.shown{animation:none!important}}
.cover.ph{padding-right:520px}
.cover .photo{position:absolute;right:88px;top:96px;bottom:72px;width:380px;margin:0}
.cover .photo img{width:100%;height:calc(100% - 30px);object-fit:cover;display:block}
.cover .photo figcaption{font-size:15px;color:var(--sub);margin-top:8px}
.cover.ph h1{font-size:74px}
.talk{display:flex;flex-direction:column;gap:18px;align-items:flex-start}
.talk .bb{background:var(--soft);font-size:40px;line-height:1.35;font-weight:700;letter-spacing:-.03em;padding:20px 30px;border-radius:4px 26px 26px 26px;max-width:960px}
.talk .bb small{display:block;font-size:22px;font-weight:600;color:var(--sub);margin-top:6px}
.talk.me{align-items:flex-end}
.talk.me .bb{background:var(--ink);color:var(--bg);border-radius:26px 4px 26px 26px}
.talk.me .bb small{color:#BDB8AE}
.talk .nm{font-size:20px;font-weight:700;color:var(--sub);margin-bottom:-8px}
.dg{display:grid;gap:7px;align-content:start}
.dg i{aspect-ratio:1;border-radius:50%;border:2px solid var(--ink)}
.dg i.f{background:var(--ink)}.dg i.r{background:var(--red);border-color:var(--red)}
.dots{flex-direction:row!important;gap:64px;align-items:center}
.dots .tx{flex:1;min-width:0}
.dots .tx h2{margin-bottom:18px}
.dots .tx p{font-size:30px;line-height:1.45}
.dots .tx .lg{font-size:22px;color:var(--sub);margin-top:22px;display:flex;gap:26px;flex-wrap:wrap}
.dots .tx .lg span{display:inline-flex;align-items:center;gap:8px}
.dots .tx .lg i{width:20px;height:20px;border-radius:50%;border:2px solid var(--ink);display:inline-block}
.bars .br{display:grid;grid-template-columns:170px 1fr;align-items:center;gap:20px;padding:13px 0;border-top:1px solid var(--line)}
.bars .br:first-of-type{border-top:2px solid var(--ink)}
.bars .br b{font-size:28px;font-weight:800}
.bars .br div{display:flex;align-items:center;gap:16px}
.bars .br u{display:block;height:38px;background:var(--ink);min-width:3px}
.bars .br.x u{background:var(--red)}
.bars .br span{font-size:28px;font-weight:800;font-variant-numeric:tabular-nums;white-space:nowrap}
.bars .br.x span{color:var(--red)}
.nw{position:relative}.qm{position:absolute;left:0;top:0;font-size:230px;line-height:.95;font-weight:900;color:var(--line)}.qm small{display:block;font-size:26px;font-weight:700;color:var(--sub);margin-top:26px;letter-spacing:-.02em}.hid.shown+.qm{display:none}
.ask{font-size:34px;font-weight:700;margin-bottom:22px}
.vote .ab{display:grid;grid-template-columns:1fr 1fr;gap:56px}
.vote .ab div{border-top:2px solid var(--ink);padding-top:18px;font-size:40px;line-height:1.3;font-weight:800;letter-spacing:-.03em;min-height:170px}
.vote .ab b{display:block;font-size:70px;font-weight:900;line-height:1;margin-bottom:14px}
.vote .hand{font-size:24px;color:var(--sub);margin-top:6px}
.vote .ans{font-size:31px;line-height:1.4;font-weight:700;margin-top:22px;background:var(--soft);padding:20px 26px}
.vote .ans em{font-style:normal;color:var(--red);font-weight:900;margin-right:12px}
#bar{position:fixed;left:0;right:0;bottom:0;height:52px;background:var(--ink);color:#fff;display:flex;align-items:center;gap:6px;padding:0 14px;font-size:14px}
#bar .t{font-weight:700;margin-right:auto;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#bar button,#bar a{font:inherit;font-weight:600;color:#fff;background:none;border:1px solid rgba(255,255,255,.35);border-radius:2px;height:34px;padding:0 12px;cursor:pointer;text-decoration:none;display:inline-flex;align-items:center;white-space:nowrap}
#bar button:hover,#bar a:hover{background:#fff;color:var(--ink)}
#bar #cnt{font-variant-numeric:tabular-nums;min-width:56px;text-align:center}
@media(max-width:640px){#bar .t,#bar .x{display:none}#bar{justify-content:center}}
:fullscreen #bar{display:none}:fullscreen #fit{bottom:0}
@media print{@page{size:1280px 720px;margin:0}html,body{overflow:visible;height:auto;background:#fff}#bar{display:none}#fit{position:static;display:block}#stage{transform:none!important;height:auto;overflow:visible}.s{display:flex!important;position:relative;height:720px;break-after:page}.hid{visibility:visible!important}.qm{display:none!important}.s.on>*,.hid.shown{animation:none!important}.act .tm em{display:none}}
'''

JS = r'''
(function(){
var S=[].slice.call(document.querySelectorAll('.s')),i=0,st=document.getElementById('stage'),fit=document.getElementById('fit'),cnt=document.getElementById('cnt');
S.forEach(function(s,k){var p=document.createElement('div');p.className='pg';p.textContent=(k+1)+' / '+S.length;s.appendChild(p)});
function show(n){i=Math.max(0,Math.min(S.length-1,n));S.forEach(function(s,k){s.classList.toggle('on',k===i)});cnt.textContent=(i+1)+' / '+S.length;try{history.replaceState(null,'','#'+(i+1))}catch(e){}}
function step(){var s=S[i],h=s.querySelector('.hid:not(.shown)');if(!h)return false;var g=h.getAttribute('data-g');if(g){[].forEach.call(s.querySelectorAll('.hid[data-g="'+g+'"]'),function(x){x.classList.add('shown')})}else h.classList.add('shown');return true}
function fwd(){if(!step())show(i+1)}
function scale(){var k=Math.min(fit.clientWidth/1280,fit.clientHeight/720);st.style.transform='scale('+k+')'}
addEventListener('resize',scale);document.addEventListener('fullscreenchange',function(){setTimeout(scale,60)});scale();
addEventListener('keydown',function(e){var k=e.key;
 if(k==='ArrowRight'||k==='PageDown'||k===' '||k==='Enter'){e.preventDefault();fwd()}
 else if(k==='ArrowLeft'||k==='PageUp'||k==='Backspace'){e.preventDefault();show(i-1)}
 else if(k==='Home')show(0);else if(k==='End')show(S.length-1);
 else if(k==='f'||k==='F')full()});
function full(){if(document.fullscreenElement)document.exitFullscreen();else if(document.documentElement.requestFullscreen)document.documentElement.requestFullscreen()}
st.addEventListener('click',function(e){if(e.target.closest('a,button'))return;var r=st.getBoundingClientRect();if((e.clientX-r.left)<r.width*.3)show(i-1);else fwd()});
var x0=null;st.addEventListener('touchstart',function(e){x0=e.touches[0].clientX},{passive:true});
st.addEventListener('touchend',function(e){if(x0===null)return;var d=e.changedTouches[0].clientX-x0;x0=null;if(Math.abs(d)>50){if(d<0)fwd();else show(i-1);e.preventDefault()}});
document.getElementById('bp').onclick=function(){show(i-1)};document.getElementById('bn').onclick=fwd;
[].forEach.call(document.querySelectorAll('.tm'),function(b){var tot=parseInt(b.getAttribute('data-m'),10)*60,left=tot,t=null,n=b.querySelector('span'),h=b.querySelector('em');
 function f(x){var m=Math.floor(x/60),s=x%60;return m+':'+(s<10?'0':'')+s}
 function stop(){clearInterval(t);t=null;b.classList.remove('run')}
 b.onclick=function(e){e.stopPropagation();
  if(b.classList.contains('end')){b.classList.remove('end');left=tot;n.innerHTML=(tot/60)+'<small>분</small>';h.textContent='누르면 시간을 잽니다';return}
  if(t){stop();h.textContent='멈춤 · 누르면 이어서';return}
  b.classList.add('run');h.textContent='누르면 멈춥니다';n.textContent=f(left);
  t=setInterval(function(){left--;if(left<=0){stop();b.classList.add('end');n.textContent='끝';h.textContent='누르면 처음으로';return}n.textContent=f(left)},1000)}});
document.getElementById('bf').onclick=full;document.getElementById('bpr').onclick=function(){print()};
show((parseInt(location.hash.slice(1),10)||1)-1);
})();
'''

FONT = '<link rel="stylesheet" as="style" crossorigin href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">'


def sec(cls, body):
    return '<section class="s %s"><div class="hd"><i></i>광평중학교 STOP 도박예방교육 · {LAB}</div>%s</section>' % (cls, body)


def cover(over, title, sub, els, img=''):
    st = ''.join('<div class="%s"><b>%s</b>%s</div>' % ('a' if c in els else '', c, EL[c]) for c in 'STOP')
    if img:
        return sec('cover ph', '<p class="k">%s</p><h1>%s</h1><p class="sub">%s</p><div class="stop">%s</div><figure class="photo"><img src="../img/%s" alt=""><figcaption>AI로 재현한 사진입니다.</figcaption></figure>' % (over, title, sub, st, img))
    return sec('cover', '<p class="k">%s</p><h1>%s</h1><p class="sub">%s</p><div class="stop">%s</div>' % (over, title, sub, st))


def q(text, sub='', k='생각 열기'):
    return sec('q', '<p class="k">%s</p><p class="big">%s</p>%s' % (k, text, '<p class="sub">%s</p>' % sub if sub else ''))


def pt(title, items, k=''):
    li = ''.join('<li>%s</li>' % x for x in items)
    return sec('pt', '%s<h2>%s</h2><ul>%s</ul>' % ('<p class="k">%s</p>' % k if k else '', title, li))


def num(n, unit, cap, k='', ask=''):
    kk = '<p class="k">%s</p>' % k if k else ''
    if ask:
        return sec('num', '%s<p class="ask">%s</p><div class="nw"><div class="hid"><div class="n">%s<small>%s</small></div><p class="c">%s</p></div><div class="qm">?<small>예상을 말한 다음 화면을 누릅니다</small></div></div>' % (kk, ask, n, unit, cap))
    return sec('num', '%s<div class="n">%s<small>%s</small></div><p class="c">%s</p>' % (kk, n, unit, cap))


def vote(title, a, b, ans='', why='', k='예상 대결'):
    tail = ('<p class="ans hid"><em>%s</em>%s</p>' % (ans, why)) if ans else '<p class="ans">답은 수업 끝에 다시 묻습니다.</p>'
    return sec('vote', '<p class="k">%s</p><h2>%s</h2><div class="ab"><div><b>A</b>%s</div><div><b>B</b>%s</div></div><p class="hand">하나, 둘, 셋에 손을 듭니다. 몇 명씩인지 칠판에 적어 둡니다.</p>%s' % (k, title, a, b, tail))


def tbl(title, head, rows, k='', foot='', rv=''):
    th = ''.join('<th>%s</th>' % h for h in head)

    def td(c, ri, ci):
        if rv and ci > 0:
            return '<td class="hid" data-g="%d">%s</td>' % (ri if rv == 'row' else ci, c)
        return '<td>%s</td>' % c
    tr = ''.join('<tr>%s</tr>' % ''.join(td(c, ri + 1, ci) for ci, c in enumerate(r)) for ri, r in enumerate(rows))
    return sec('tb', '%s<h2>%s</h2><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table>%s'
               % ('<p class="k">%s</p>' % k if k else '', title, th, tr, '<p class="foot">%s</p>' % foot if foot else ''))


def act(label, title, steps, minutes, link=None):
    ol = ''.join('<li>%s</li>' % x for x in steps)
    go = '<a class="go" href="%s" target="_blank" rel="noopener">%s 열기 →</a>' % link if link else ''
    return sec('act', '<p class="k">%s</p><h2>%s</h2><ol>%s</ol>%s<button class="tm" data-m="%s" type="button"><span>%s<small>분</small></span><em>누르면 시간을 잽니다</em></button>' % (label, title, ol, go, minutes, minutes))


def two(title, a, b, k=''):
    return sec('', '%s<h2>%s</h2><div class="two"><div><h3>%s</h3><p>%s</p></div><div><h3>%s</h3><p>%s</p></div></div>'
               % ('<p class="k">%s</p>' % k if k else '', title, a[0], a[1], b[0], b[1]))


def talk(title, lines, k='', who='', me=False):
    body = ''.join('<p class="bb">%s%s</p>' % (t.strip('«»'), '<small>%s</small>' % x if x else '') for t, x in lines)
    return sec('', '%s<h2>%s</h2><div class="talk%s">%s%s</div>' % ('<p class="k">%s</p>' % k if k else '', title, ' me' if me else '', '<span class="nm">%s</span>' % who if who else '', body))


def dots(title, total, cols, marks, text, legend, k='', px=44):
    # marks: {번호: 'f' 또는 'r'}
    cells = ''.join('<i class="%s"></i>' % marks.get(i, '') for i in range(total))
    lg = ''.join('<span><i style="%s"></i>%s</span>' % (st, nm) for st, nm in legend)
    return sec('dots', '<div class="dg" style="grid-template-columns:repeat(%d,%dpx)">%s</div><div class="tx">%s<h2>%s</h2><p>%s</p><div class="lg">%s</div></div>'
               % (cols, px, cells, '<p class="k">%s</p>' % k if k else '', title, text, lg))


def bars(title, rows, k='', foot=''):
    mx = max(v for _, v, _, _ in rows)
    body = ''.join('<div class="br%s"><b>%s</b><div><u style="width:%.1f%%"></u><span>%s</span></div></div>' % (' x' if hot else '', nm, max(0.4, v * 78.0 / mx), lab) for nm, v, lab, hot in rows)
    return sec('bars', '%s<h2>%s</h2>%s%s' % ('<p class="k">%s</p>' % k if k else '', title, body, '<p class="foot">%s</p>' % foot if foot else ''))


def say(title, lines, k=''):
    body = ''.join('<p class="say">%s%s</p>' % (t, '<small>%s</small>' % s if s else '') for t, s in lines)
    return sec('', '%s<h2>%s</h2>%s' % ('<p class="k">%s</p>' % k if k else '', title, body))


def box(title, label, text, after='', k=''):
    return sec('', '%s<h2>%s</h2><div class="box"><b>%s</b>%s</div>%s' % ('<p class="k">%s</p>' % k if k else '', title, label, text, after))


def look(rows):
    return pt('오늘 수업 돌아보기', rows + ['<small>활동지 끝의 STOP 체크리스트에 표시합니다.</small>'], k='돌아보기')


def helps(n1332=False):
    third = ('<div><b>1332</b><span>금융감독원<br>대리입금, 불법 빚 독촉 신고</span></div>' if n1332
             else '<div><b style="font-size:60px;line-height:1.55">선생님</b><span>담임, 상담 선생님<br>말하면 함께 길을 찾습니다</span></div>')
    return sec('', '<p class="k">P 함께하기</p><h2>혼자 해결하지 않아도 됩니다</h2><div class="help">'
               '<div><b>1336</b><span>한국도박문제예방치유원<br>매일 오전 9시~밤 10시</span></div>'
               '<div><b>1388</b><span>청소년상담<br>24시간</span></div>%s</div>'
               '<p class="foot">빨리 말할수록 쉽게 끝납니다.</p>' % third)


def lines(title):
    """애쉬의 선분 그림. 답(나)은 화면을 누르면 나온다."""
    ln = lambda x, h, t: '<line x1="%d" y1="%d" x2="%d" y2="300" stroke="currentColor" stroke-width="8"/><text x="%d" y="350" text-anchor="middle">%s</text>' % (x, 300 - h, x, x, t)
    return sec('', '<p class="k">생각 열기</p><h2>%s</h2><svg viewBox="0 0 1100 370" style="width:100%%;height:370px;font-size:34px;font-weight:800;fill:currentColor">%s<line x1="330" y1="0" x2="330" y2="350" stroke="#D9D4CA" stroke-width="2"/>%s</svg><p class="foot" style="font-size:28px"><span class="hid">답은 «나»입니다. 눈으로 보면 누구나 압니다.</span></p>'
               % (title, ln(160, 210, '보기'), ln(520, 270, '가') + ln(730, 210, '나') + ln(940, 150, '다')))


REF3 = say('거절은 세 단계', [('① 싫다고 분명히 말하기', '«나는 안 해.»'), ('② 까닭은 짧게', '«돈 걸리는 건 안 해.»'), ('③ 다른 것 제안하기, 또는 자리 뜨기', '«그거 말고 농구하러 가자.»')], k='O 멈추기')

D = []


def deck(fn, lab, title, ws, slides):
    D.append((fn, lab, title, ws, slides))


# ------------------------------------------------------------ 1학년 1회
deck('g1-1', '1학년 1회', '게임 속 뽑기와 도박 구별하기', 'g1-1', [
    cover('1학년 표준 프로그램 1회 · 알아보고 따져 보기', '게임 속 뽑기와<br>도박 구별하기', '뽑기는 계속하면 나올까요', 'ST', 'cover.jpg'),
    q('원하는 것이 안 나왔습니다.<br>한 번 더 뽑으면 나올까요?', '손을 들어 봅니다. 뽑기에 쓴 돈은 말하지 않아도 됩니다.'),
    vote('확률 1%인 뽑기를<br>100번 하면?', '반드시 한 번은<br>나온다', '안 나올 수도<br>있다', '', ''),
    pt('오늘 할 일', ['<b>S 살펴보기</b> 뽑기와 도박의 닮은 점 찾기', '<b>T 따져 보기</b> 확률 1%가 뜻하는 것 실험하기', '끝나면 «계속하면 나온다»는 말에 답할 수 있습니다.']),
    pt('도박의 세 조건', ['<b>돈이나 값진 것을 건다</b>', '<b>결과가 우연으로 정해진다</b>', '<b>결과에 따라 얻거나 잃는다</b>'], k='S 살펴보기'),
    act('활동 1 · S', '뽑기와 도박, 닮은 점 찾기', ['세 사례가 조건에 맞으면 ○, 아니면 ×', '1번: 닮은 점과 다른 점을 한 가지씩 쓰기', '짝과 견주어 보기'], 10),
    tbl('함께 확인', ['사례', '돈을 건다', '우연', '얻거나 잃는다'],
        [['돈을 내고 하는 게임 속 뽑기', '○', '○', '○'], ['친구끼리 돈을 건 내기', '○', '○', '○'], ['참가비 없는 경품 추첨', '<em>×</em>', '○', '<em>×</em>']],
        foot='건 것이 없으면 잃을 것도 없습니다.'),
    two('«게임이니까 괜찮다»?', ('다른 점', '얻는 것이 게임 안에서만 쓰입니다. 나이 등급 같은 정해진 규칙 안에서 운영됩니다.'),
        ('닮은 점', '돈을 내고, 우연에 맡기고, 얻거나 잃습니다. 아이템을 돈으로 바꿔 거래하기 시작하면 경계가 흐려집니다.')),
    q('확률 1% 뽑기를<br>100명이 100번씩 뽑습니다.<br>빈손은 몇 명일까요?', '한 번에 1,000원. 예상을 활동지에 먼저 씁니다.', k='T 따져 보기'),
    act('활동 2 · T', '뽑기 실험실', ['내 예상을 활동지에 쓰기', '50번, 100번으로 실험하고 결과 옮겨 적기', '2번: «100번이면 반드시 나온다»를 반박하기'], 20, ('../gacha.html', '뽑기 실험실')),
    num('37', '명', '100번을 뽑아도 100명 가운데 약 37명은 얻지 못합니다. 그 사람들이 쓴 돈은 한 사람에 10만 원입니다.', k='실험 결과', ask='100명 가운데 빈손은 몇 명? 우리 반 예상과 견줍니다.'),
    dots('100명 가운데 37명', 100, 10, {41: 'f', 19: 'f', 50: 'f', 83: 'f', 6: 'f', 9: 'f', 68: 'f', 12: 'f', 46: 'f', 74: 'f', 7: 'f', 64: 'f', 27: 'f', 4: 'f', 11: 'f', 55: 'f', 53: 'f', 8: 'f', 30: 'f', 85: 'f', 70: 'f', 54: 'f', 89: 'f', 72: 'f', 15: 'f', 28: 'f', 77: 'f', 97: 'f', 95: 'f', 90: 'f', 5: 'f', 17: 'f', 37: 'f', 96: 'f', 18: 'f', 75: 'f', 39: 'f'}, '검은 점이 100번을 뽑고도 얻지 못한 사람입니다. 내 자리는 어디일까요.', [('background:var(--ink)', '빈손 37명'), ('', '얻은 사람 63명')], k='실험 결과를 점으로'),
    tbl('한 번도 못 뽑을 확률', ['뽑는 횟수', '쓴 돈', '빈손일 확률'], [['50번', '50,000원', '약 61%'], ['100번', '100,000원', '약 <em>37%</em>'], ['200번', '200,000원', '약 13%']],
        foot='0.99를 뽑는 횟수만큼 곱한 값입니다.', rv='row'),
    vote('아흔아홉 번 꽝이었습니다.<br>백 번째 뽑기의 확률은?', '이제 나올 때가 됐다.<br>확률이 올라갔다', '똑같이 1%다', 'B', '뽑기는 앞에서 몇 번 꽝이었는지 기억하지 않습니다.'),
    pt('왜 그럴까', ['뽑기는 <b>앞 결과를 기억하지 않습니다.</b>', '아흔아홉 번 꽝이었어도 백 번째 확률은 <b>똑같이 1%</b>입니다.', '«이만큼 썼으니 이제 나올 때»는 느낌일 뿐입니다.']),
    vote('다시 묻습니다.<br>확률 1%인 뽑기를 100번 하면?', '반드시 한 번은<br>나온다', '안 나올 수도<br>있다', 'B', '100명 가운데 약 37명은 한 번도 얻지 못합니다. 처음 손든 수와 견주어 봅니다.', k='다시 대결'),
    act('정리', '한 줄씩 남기기', ['새로 안 것', '아직 궁금한 것', '내 생각', '짝과 바꾸어 읽기'], 5),
    act('시간이 남으면 · 마무리 놀이', 'STOP OX 서바이벌', ['모두 일어섭니다', '맞으면 서 있고, 틀리면 앉습니다', '끝까지 서 있는 사람은 몇 명일까요'], 5, ('../quiz.html', 'OX 서바이벌')),
    look(['뽑기와 도박의 닮은 점을 말할 수 있다. (S)', '확률 1%가 «100번에 한 번 보장»이 아님을 설명할 수 있다. (T)']),
    helps(),
])

# ------------------------------------------------------------ 1학년 2회
deck('g1-2', '1학년 2회', '권유하는 친구 거절하기', 'g1-2', [
    cover('1학년 표준 프로그램 2회 · 멈추고 함께하기', '권유하는 친구<br>거절하기', '친한 친구가 권하면 왜 더 어려울까요', 'OP', 'e-promo.jpg'),
    lines('왼쪽 선과 길이가 같은 것은?'),
    q('앞에 앉은 여섯 명이<br>모두 «가»라고 답했습니다.<br>일곱 번째인 나는?', '뭐라고 답할지 손을 들어 봅니다. 따라 간다고 해도 이상하지 않습니다.'),
    num('4명 중 3명', '', '적어도 한 번은 틀린 답을 따라 말했습니다. 눈에 뻔히 보이는데도 혼자 다르게 말하기가 어려웠기 때문입니다.', k='심리학자 애쉬의 선분 실험', ask='틀린 답을 한 번이라도 따라 말한 사람은 얼마나 될까요?'),
    q('친한 친구가<br>«딱 한 판만 해 봐»라고 합니다.<br>거절하기 쉬울까요?', '어려운 까닭을 한 낱말로 말해 봅니다.'),
    pt('오늘 할 일', ['<b>O 멈추기</b> 권하는 말이 노리는 마음 알아차리기', '<b>O 멈추기</b> 나의 거절 문장 만들고 말해 보기', '<b>P 함께하기</b> 힘든 친구와 함께 갈 곳 알기']),
    talk('권하는 말 세 가지', [('«딱 한 판만 해 봐. 돈은 내가 대 줄게.»', ''), ('«너만 안 해. 우리 반 애들 다 해.»', ''), ('«안 할 거면 이제 같이 안 논다.»', '')], k='O 멈추기', who='친구'),
    act('활동 1 · O', '권하는 말 뜯어보기', ['세 말이 각각 내 어떤 마음을 건드리는지 쓰기', '모둠에서 가장 흔들리는 말 하나 고르기'], 10),
    tbl('이 말이 노리는 마음', ['친구의 말', '노리는 마음'], [['돈은 내가 대 줄게', '공짜니까 손해 볼 게 없다는 마음'], ['너만 안 해', '혼자만 빠질까 봐 불안한 마음'], ['같이 안 논다', '친구를 잃을까 두려운 마음']], rv='row',
        foot='권하는 말은 도박의 재미가 아니라 <b>관계</b>를 건드립니다.'),
    REF3,
    vote('어느 쪽이 더 잘 통할까요', '까닭을 길고 자세하게<br>설명한다', '짧은 말을<br>되풀이한다', 'B', '길게 말하면 틈이 생기고, 상대는 그 틈을 파고듭니다.'),
    two('짧게, 되풀이해서', ('길게 설명하면', '«그게 왜냐면… 엄마가… 나중에…» 틈이 생기고, 상대는 그 틈을 파고듭니다.'), ('짧게 되풀이하면', '«나는 안 해.» «그래도 안 해.» 같은 말을 되풀이하면 상대가 더 할 말이 없습니다.')),
    act('활동 2 · O', '나의 거절 문장', ['말 하나를 골라 세 단계로 문장 쓰기', '거절 톡 연습장에서 끈질긴 친구 물리치기. 몇 번 만에 물러날까요', '짝과 역할을 바꿔 말해 보기. 눈을 보고 또렷하게'], 15, ('../refuse.html', '거절 톡 연습장')),
    q('친구가 털어놓습니다.<br>«사실 벌써 돈을 좀 잃었어.»<br>뭐라고 할까요?', '', k='P 함께하기'),
    act('활동 3 · P', '혼자 두지 않기', ['친구에게 해 줄 한마디 쓰기', '함께 찾아갈 사람이나 기관 쓰기'], 10),
    two('도움이 되는 말', ('이렇게', '«말해 줘서 고마워. 혼자 갚으려고 하지 말고 나랑 같이 선생님께 가 보자.»'), ('이건 돕는 게 아닙니다', '«내가 빌려줄게.» 빚을 갚아 주면 다시 걸 돈이 생기고, 빌려준 사람도 묶입니다.')),
    two('선분 실험의 뒷이야기', ('모두 틀린 답을 말할 때', '많은 사람이 따라 갔습니다.'), ('한 명이 바른 답을 말하면', '따라 하는 사람이 크게 줄었습니다. 내 거절은 옆 친구에게도 힘이 됩니다.')),
    q('우리 반에서<br>가장 말하기 쉬운<br>거절 문장은?', '하나를 골라 하나, 둘, 셋에 함께 소리 내어 읽습니다.', k='정리'),
    act('시간이 남으면 · 마무리 놀이', 'STOP OX 서바이벌', ['모두 일어섭니다', '맞으면 서 있고, 틀리면 앉습니다', '끝까지 서 있는 사람은 몇 명일까요'], 5, ('../quiz.html', 'OX 서바이벌')),
    look(['권하는 말이 노리는 마음을 알아차릴 수 있다. (O)', '나의 거절 문장을 세 단계로 말할 수 있다. (O)', '친구와 함께 도움을 청할 곳을 안다. (P)']),
    helps(),
])

# ------------------------------------------------------------ 2학년 1회
AD = '신규 가입 즉시 3만 포인트! 첫 충전 금액 100% 추가 지급. 오늘 자정 마감, 선착순 50명. 친구를 추천하면 1만 포인트 더. 환전 3분.'
deck('g2-1', '2학년 1회', '도박 사이트 가입 유인 따져 보기', 'g2-1', [
    cover('2학년 표준 프로그램 1회 · 알아보고 따져 보기', '도박 사이트<br>가입 유인 따져 보기', '공짜 포인트의 값은 얼마일까요', 'ST', 'e-hide.jpg'),
    q('«가입만 하면 3만 포인트»<br>정말 공짜일까요?', '공짜로 주는 쪽은 무엇을 얻을지 생각해 봅니다.'),
    pt('오늘 할 일', ['<b>S 살펴보기</b> 광고가 쓰는 유인 장치 찾기', '<b>T 따져 보기</b> 손실 계산표로 «공짜 돈»의 값 구하기']),
    vote('공짜 3만 포인트.<br>주는 쪽은 손해일까요', '손해다.<br>그냥 주는 돈이니까', '이득이다.<br>받은 사람이 더 쓰게 되니까', '', ''),
    num('58.5', '%', '중학생 절반이 넘게 도박 홍보물을 본 적이 있다고 답했습니다.<br><span style="font-size:22px;font-weight:500;color:var(--sub)">한국도박문제예방치유원, 2025년 청소년 도박 실태조사</span>', k='S 살펴보기', ask='도박 광고를 본 적이 있는 중학생은 몇 %일까요?'),
    box('광고 해부', '수업용으로 꾸며 낸 광고', AD, '<p class="sub">이 광고가 사람을 끌어들이려고 쓴 장치는 몇 가지일까요?</p>', k='S 살펴보기'),
    act('활동 1 · S', '광고 해부', ['장치마다 광고 속 문구 찾아 쓰기', '광고가 말하지 않는 것 쓰기', '선생님 화면의 AI 결과와 견주어 놓친 것 쓰기'], 15, (TTAK, '딱 한 판만')),
    tbl('유인 장치 넷', ['장치', '광고 속 문구', '말하지 않는 것'],
        [['공짜 돈', '3만 포인트, 100% 추가 지급', '일정 금액 이상 걸어야 찾을 수 있다는 조건'], ['시간 압박', '오늘 자정, 선착순 50명', '따져 볼 시간을 주지 않으려는 것'],
         ['친구 끌어들이기', '추천하면 1만 포인트', '추천한 사람도 모집책이 됨'], ['믿게 하기', '환전 3분', '실제로는 찾지 못하게 막는 경우']]),
    q('건 돈의 90%만 돌려주는 게임.<br>1,000원씩 100판을 하면<br>얼마를 잃을까요?', '«평균적으로»라는 말에 주의합니다.', k='T 따져 보기'),
    act('활동 2 · T', '손실 계산표', ['10판, 100판, 500판의 건 돈 합계 쓰기', '평균적으로 돌려받는 돈과 손실 쓰기', '1번: 3만 포인트는 몇 판 만에 사라질까'], 15),
    tbl('손실 계산표', ['판 수', '건 돈 합계', '돌려받는 돈', '평균 손실'], [['10판', '10,000원', '9,000원', '1,000원'], ['100판', '100,000원', '90,000원', '<em>10,000원</em>'], ['500판', '500,000원', '450,000원', '<em>50,000원</em>']], rv='row',
        foot='한 판마다 평균 100원씩 사라집니다. 판 수가 늘수록 손실도 그만큼 늘어납니다.'),
    bars('판 수가 늘면 손실도 늘어납니다', [('10판', 1000, '−1,000원', False), ('100판', 10000, '−10,000원', False), ('500판', 50000, '−50,000원', True)], k='평균 손실', foot='한 판마다 평균 100원. 운영자에게는 판 수가 곧 수입입니다.'),
    num('300', '판', '3만 포인트는 평균 300판이면 사라집니다. 공짜 돈이 아니라 300판을 하게 만드는 미끼입니다.', k='30,000 ÷ 100', ask='3만 포인트는 몇 판을 버틸까요?'),
    vote('다시 묻습니다.<br>공짜 3만 포인트, 주는 쪽은', '손해다', '이득이다', 'B', '300판을 하는 동안 제 돈을 충전하게 됩니다. 처음 손든 수와 견주어 봅니다.', k='다시 대결'),
    pt('운영자 쪽에서 보면', ['판 수가 늘수록 운영자가 법니다.', '그래서 광고는 <b>더 오래, 더 여럿이</b> 하게 만듭니다.', '«공짜»라는 말을 보면 <b>숨은 조건</b>부터 찾습니다.']),
    q('이런 광고를 만나면<br>나는 ______ 하겠다.', '나의 디지털 선언문입니다. 활동지 2번에 한 문장으로 씁니다. 이름은 쓰지 않습니다.', k='정리'),
    act('시간이 남으면 · 마무리 놀이', 'STOP OX 서바이벌', ['모두 일어섭니다', '맞으면 서 있고, 틀리면 앉습니다', '끝까지 서 있는 사람은 몇 명일까요'], 5, ('../quiz.html', 'OX 서바이벌')),
    look(['광고 속 유인 장치를 세 가지 이상 찾을 수 있다. (S)', '판 수가 늘수록 손실이 커짐을 계산으로 보일 수 있다. (T)']),
    helps(),
])

# ------------------------------------------------------------ 2학년 2회
deck('g2-2', '2학년 2회', '돈거래·계좌 대여 권유 대처하기', 'g2-2', [
    cover('2학년 표준 프로그램 2회 · 멈추고 함께하기', '돈거래·계좌 대여<br>권유 대처하기', '빌려주는 순간 내 일이 됩니다', 'OP', 'e-police.jpg'),
    q('«통장 하루만 빌려줘.<br>10만 원 줄게.»<br>빌려줘도 될까요?', '하루만인데 무슨 일이 생길까요.'),
    pt('오늘 할 일', ['<b>O 멈추기</b> 돈이 걸린 부탁이 어디로 이어지는지 알기', '<b>O 멈추기</b> 거절 문장 만들고 말해 보기', '<b>P 함께하기</b> 이미 들어줬을 때 할 일 알기']),
    talk('돈이 걸린 부탁 셋', [('«통장이랑 체크카드 하루만 빌려줘. 10만 원 줄게.»', ''), ('«5만 원 빌려줄게. 다음 주에 8만 원으로 갚아.»', ''), ('«내 이름으로는 안 돼서 그래. 이 계좌로 대신 보내 줘.»', '')], k='O 멈추기', who='아는 형, 친구'),
    act('활동 1 · O', '이 부탁, 들어주면 어떻게 될까', ['부탁마다 나에게 생길 수 있는 일 쓰기', '모둠에서 견주어 보기'], 15),
    vote('빌려준 통장이 범죄에 쓰였습니다.<br>조사받는 사람은?', '빌려 간 사람만', '빌려준 사람도', 'B', '대가를 받고 통장과 카드를 빌려주는 것부터 법으로 금지돼 있습니다.'),
    pt('통장을 빌려주면', ['돈을 받고 통장과 카드를 빌려주는 일은 <b>법으로 금지</b>돼 있습니다. (전자금융거래법, 5년 이하 징역 또는 3천만 원 이하 벌금)', '그 계좌가 범죄에 쓰이면 <b>빌려준 사람도</b> 조사와 처벌을 받을 수 있습니다.', '내 이름의 계좌 거래가 막힐 수 있습니다.']),
    num('60', '%', '5만 원을 빌려 일주일 뒤 8만 원을 갚으면 한 주 이자가 60%입니다. 법이 정한 한도는 한 해에 20%입니다.', k='일주일 이자', ask='5만 원 빌리고 일주일 뒤 8만 원. 이자는 몇 %일까요?'),
    pt('이미 빌렸다면', ['한 해 이자가 60%를 넘는 불법 대부 계약은 <b>원금과 이자가 모두 무효</b>입니다. (대부업법, 2025년 7월 시행)', '혼자 갚으려고 더 빌리지 않습니다.', '<b>1332</b>에 알리면 독촉을 막는 데 도움을 받을 수 있습니다.']),
    pt('대신 보내 주면', ['도박 자금을 옮기는 일에 <b>내 이름</b>이 남습니다.', '«잠깐만», «한 번만»이라는 부탁일수록 까닭을 묻습니다.', '까닭을 말하지 못하는 돈은 옮기지 않습니다.']),
    REF3.replace('«돈 걸리는 건 안 해.»', '«빌려준 사람도 처벌받는대.»').replace('«그거 말고 농구하러 가자.»', '«급한 거면 같이 선생님한테 말하자.»').replace('«나는 안 해.»', '«안 돼. 통장은 못 빌려줘.»'),
    act('활동 2 · O', '나의 거절 문장', ['부탁 하나를 골라 세 단계로 문장 쓰기', '거절 톡 연습장 4~6번. 끈질김을 0으로 만들기', '짝과 역할을 바꿔 말해 보기'], 15, ('../refuse.html', '거절 톡 연습장')),
    pt('이미 들어줬다면', ['<b>① 알리기</b> 혼자 갚거나 숨기지 않고 보호자와 담임 선생님께 바로', '<b>② 남기기</b> 주고받은 대화와 입금 내역을 지우지 않기', '<b>③ 멈추기</b> 은행에 거래를 멈춰 달라고 하고 1332나 112에 알리기', '더 빌려서 갚지 않습니다.'], k='P 함께하기'),
    act('활동 3 · P', '이미 들어줬다면', ['순서 카드 넷을 차례대로 놓기', '친구가 지금 해야 할 일을 차례대로 쓰기'], 5),
    say('손가락을 꼽으며 두 번', [('① 알리기', '보호자와 선생님께 바로'), ('② 남기기', '대화와 입금 내역은 지우지 않기'), ('③ 멈추기', '은행, 1332, 112')], k='정리'),
    act('시간이 남으면 · 마무리 놀이', 'STOP OX 서바이벌', ['모두 일어섭니다', '맞으면 서 있고, 틀리면 앉습니다', '끝까지 서 있는 사람은 몇 명일까요'], 5, ('../quiz.html', 'OX 서바이벌')),
    look(['돈거래와 계좌 대여가 어떤 일로 이어지는지 말할 수 있다. (O)', '돈이 걸린 부탁을 세 단계로 거절할 수 있다. (O)', '문제가 생겼을 때 알릴 사람과 기관을 안다. (P)']),
    helps(True),
])

# ------------------------------------------------------------ 3학년 1회
POST = '어제 5만 원으로 시작해서 3시간 만에 120만 원. 인증 사진 올린다. 방법 궁금한 사람은 쪽지 줘. 자리 얼마 안 남았음.'
deck('g3-1', '3학년 1회', '가짜 당첨 인증 가려내기', 'g3-1', [
    cover('3학년 표준 프로그램 1회 · 알아보고 따져 보기', '가짜 당첨 인증<br>가려내기', '진 사람의 글은 어디에 있을까요', 'ST', 'e-empty.jpg'),
    q('로또 1등에<br>당첨될 확률은?', '1만분의 1, 10만분의 1, 100만분의 1, 그보다 작다. 느낌대로 하나를 고릅니다.'),
    num('814만', '분의 1', '정확히는 8,145,060분의 1. 구미만 한 도시 스무 곳에서 한 명을 뽑는 셈입니다. 당첨됐다는 뉴스는 매주 나오는데, 안 됐다는 뉴스는 왜 없을까요?', k='느낌과 실제', ask='실제 값은 몇 분의 1일까요?'),
    box('이 글, 믿어도 될까요', '수업용으로 꾸며 낸 글', POST, '<p class="sub">믿게 만드는 부분과 수상한 부분을 하나씩 말해 봅니다.</p>', k='S 살펴보기'),
    pt('오늘 할 일', ['<b>S 살펴보기</b> 인증 글에서 확인할 수 없는 것 찾기', '<b>T 따져 보기</b> 딴 사람만 눈에 띄는 까닭을 확률로 설명하기']),
    act('활동 1 · S', '인증 글 뜯어보기', ['세 가지를 이 글로 확인할 수 있는지 쓰기', '그렇게 본 까닭 쓰기', '선생님 화면의 AI 결과와 견주어 놓친 것 쓰기'], 15),
    tbl('확인할 수 있을까', ['살펴볼 것', '확인', '까닭'], [['정말로 딴 돈인가', '<em>없다</em>', '화면 사진은 쉽게 고칠 수 있고 남의 것을 가져올 수도 있음'], ['잃은 날은 며칠인가', '<em>없다</em>', '딴 날만 올림'], ['글쓴이가 얻는 것', '짐작됨', '쪽지로 끌어들여 가입시키면 추천 수수료']],
        foot='«자리 얼마 안 남았음»은 따져 볼 시간을 빼앗는 말입니다.'),
    q('320명이 반반 게임을<br>다섯 번씩 합니다.<br>다 맞힌 사람은 몇 명일까요?', '예상을 먼저 말해 봅니다.', k='T 따져 보기'),
    act('활동 2 · T', '320명의 반반 게임', ['회차마다 남는 사람 수 쓰기', '내 자리를 정하고 다섯 번 살아남는지 해 보기', '1번: 다 맞힌 사람만 글을 올리면 생기는 착각 쓰기'], 15, ('../proof.html', '인증 글 뒤에는')),
    tbl('회차마다 절반씩', ['시작', '1회 뒤', '2회 뒤', '3회 뒤', '4회 뒤', '5회 뒤'], [['320명', '160명', '80명', '40명', '20명', '<em>10명</em>']], rv='col',
        foot='다섯 번을 모두 맞힐 확률은 32분의 1입니다. 320 × 1/32 = 10명.'),
    dots('320명 가운데 10명', 320, 20, {0: 'r', 1: 'r', 2: 'r', 3: 'r', 4: 'r', 5: 'r', 6: 'r', 7: 'r', 8: 'r', 9: 'r'}, '빨간 점 10명만 인증 글을 올립니다. 게시판에는 빨간 점만 보입니다.', [('background:var(--red);border-color:var(--red)', '다 맞힌 10명'), ('', '중간에 진 310명')], k='게시판에 보이는 사람', px=26),
    num('310', '명', '글을 올리는 것은 다 맞힌 10명뿐입니다. 진 310명은 글을 올리지 않습니다.', k='보이지 않는 사람들', ask='글을 올리지 않는 사람은 몇 명일까요?'),
    q('다섯 번을 다 맞힌 사람이<br>여섯 번째에도 맞힐 확률은?', '', k='T 따져 보기'),
    num('1/2', '', '앞 결과는 다음 결과에 영향을 주지 않습니다. 다섯 번을 맞힌 것은 방법이 있어서가 아니라, 320명 가운데 누군가는 그렇게 되기 때문입니다.', ask='더 높다, 같다, 더 낮다 가운데 하나에 손을 듭니다.'),
    pt('인증 글을 보면 물을 것 셋', ['<b>잃은 사람은 어디 있나</b>', '<b>이 글로 글쓴이가 얻는 것은 무엇인가</b>', '<b>왜 서두르라고 하나</b>'], k='S 살펴보기'),
    q('인증 글을 보면<br>나는 먼저<br>______ 을 묻겠다.', '활동지 3번에 쓰고 한 줄이 돌아가며 읽습니다.', k='정리'),
    act('시간이 남으면 · 마무리 놀이', 'STOP OX 서바이벌', ['모두 일어섭니다', '맞으면 서 있고, 틀리면 앉습니다', '끝까지 서 있는 사람은 몇 명일까요'], 5, ('../quiz.html', 'OX 서바이벌')),
    look(['인증 글에서 확인할 수 없는 것을 짚을 수 있다. (S)', '딴 사람만 눈에 띄는 까닭을 확률로 설명할 수 있다. (T)']),
    helps(),
])

# ------------------------------------------------------------ 3학년 2회
deck('g3-2', '3학년 2회', '도박 문제로 힘든 친구 돕기', 'g3-2', [
    cover('3학년 표준 프로그램 2회 · 멈추고 함께하기', '도박 문제로<br>힘든 친구 돕기', '돕는다는 것은 무엇일까요', 'OP', 'e-friend.jpg'),
    q('진정한 친구란<br>어떤 사람일까요?', '붙임쪽지에 한 낱말로 써서 칠판에 붙입니다.'),
    q('친구가 말합니다.<br>«비밀인데… 나 빚이 좀 있어.»<br>나는 어떻게 할까요?', '정답을 말하지 않아도 됩니다. 떠오르는 마음을 나눕니다.'),
    num('26.6', '%', '중학생 100명 가운데 약 27명은 도박하는 친구를 보거나 들은 적이 있다고 답했습니다. 가장 먼저 아는 사람은 대개 친구입니다.<br><span style="font-size:22px;font-weight:500;color:var(--sub)">한국도박문제예방치유원, 2025년 청소년 도박 실태조사</span>', k='생각 열기', ask='도박하는 친구를 보거나 들은 적이 있는 중학생은 몇 %일까요?'),
    pt('오늘 할 일', ['<b>O 멈추기</b> 도움이 되는 말과 해가 되는 말 가리기', '<b>P 함께하기</b> 도움 받는 길 알기', '<b>P 함께하기</b> STOP 카드 만들기'],),
    pt('약속', ['특정한 사람을 떠올리게 하는 이야기는 하지 않습니다.', '오늘 나온 이야기를 교실 밖에서 놀림거리로 삼지 않습니다.', '말하기 어려운 일이 있으면 수업 뒤에 선생님께 따로 말합니다.']),
    act('활동 1 · O', '도움이 되는 말, 해가 되는 말', ['네 가지 말을 ○ ×로 가리기', '까닭 쓰기'], 15, ('../index.html', '7일의 톡')),
    tbl('함께 확인', ['친구에게 하는 말', '', '까닭'],
        [['«이번만 내가 빌려줄게.»', '<em>×</em>', '다시 걸 돈이 생기고 빌려준 사람도 묶임'], ['«비밀로 해 줄게.»', '<em>×</em>', '숨길수록 빚이 커짐. 비밀보다 안전이 먼저'],
         ['«혼자 힘들었겠다. 같이 선생님께 가 보자.»', '○', '탓하지 않고 함께 가겠다는 말'], ['«그러게 왜 했어.»', '<em>×</em>', '탓하는 말을 들으면 더 숨김']], rv='row'),
    vote('친구가 비밀로 해 달라고 합니다', '약속이니까<br>끝까지 비밀로 한다', '친구와 함께<br>어른에게 간다', 'B', '비밀보다 안전이 먼저입니다. 혼자 몰래 알리는 것이 아니라 함께 갑니다.'),
    two('비밀을 지킬까, 친구를 지킬까', ('비밀을 지키면', '친구는 혼자 갚으려다 더 빌리게 됩니다. 시간이 갈수록 일이 커집니다.'), ('어른에게 함께 가면', '빚 독촉을 막고, 상담과 치유를 받을 길이 열립니다. 고자질이 아니라 구조 요청입니다.')),
    act('활동 2 · P', '함께 가는 길', ['도움 받을 곳마다 무엇을 도와주는지 찾아 쓰기'], 10),
    tbl('도움 받을 곳', ['곳', '도와주는 일'], [['담임·상담 선생님', '이야기를 듣고 보호자, 전문 기관과 이어 줌'], ['1336', '도박 문제 상담과 치유. 본인과 가족, 무료'], ['1388', '청소년 고민 상담. 24시간'], ['1332', '대리입금, 불법 빚 독촉 신고와 상담']]),
    talk('첫 한마디', [('«말해 줘서 고마워.»', ''), ('«많이 힘들었겠다.»', ''), ('«같이 가 줄게.»', '해결책이나 훈계보다 들어 주겠다는 말이 먼저입니다.')], k='P 함께하기', me=True),
    act('활동 3·4 · P', 'STOP 카드 만들기', ['첫 한마디 쓰기', '앞면: 친구에게 건넬 한마디. 크게, 짧게', '뒷면: 도움 받는 곳'], 10),
    q('진정한 친구란?<br>처음 쓴 낱말을<br>바꾸고 싶은가요?', '바꾸고 싶은 사람은 쪽지를 떼어 새로 씁니다. 왜 바꾸었는지 말해 봅니다.', k='정리'),
    act('시간이 남으면 · 마무리 놀이', 'STOP OX 서바이벌', ['모두 일어섭니다', '맞으면 서 있고, 틀리면 앉습니다', '끝까지 서 있는 사람은 몇 명일까요'], 5, ('../quiz.html', 'OX 서바이벌')),
    look(['돈을 빌려주는 것이 돕는 일이 아님을 설명할 수 있다. (O)', '탓하지 않고 친구의 말을 들어 줄 수 있다. (P)', '친구와 함께 도움 받을 곳을 안내할 수 있다. (P)']),
    helps(True),
])

# ------------------------------------------------------------ 정보
deck('info', '정보 심화', '가짜 도박 광고 판별하기', 'info', [
    cover('교과 심화 · 정보 1차시', '가짜 도박 광고<br>판별하기', '내 판단과 기계의 판단을 견줍니다', 'S'),
    bars('도박 홍보물을 만난 길', [('배너·팝업', 38.7, '38.7%', True), ('문자', 33.6, '33.6%', False)], k='생각 열기', foot='가장 많은 두 길입니다. 한국도박문제예방치유원, 2025년 청소년 도박 실태조사.'),
    q('기계는 도박 광고를<br>사람보다 잘 가려낼까요?', '그렇다, 아니다로 손을 들고 까닭을 말해 봅니다.'),
    pt('오늘 할 일', ['<b>내가 먼저</b> 문구를 보고 판별하기', '<b>기계는 그다음</b> 기계의 판별과 견주기', '<b>규칙 만들기</b> 판별 근거를 «만약 ~이면»으로 나타내기']),
    pt('판별의 기준', ['<b>돈이나 값진 것을 거는가</b>', '<b>우연으로 정해지는가</b>', '<b>누가 이득을 보는가</b>', '<small>낱말이 아니라 구조를 봅니다.</small>'], k='S 살펴보기'),
    act('활동 1 · S', '내가 먼저, 기계는 그다음', ['문구마다 ○ ×와 근거 낱말 쓰기', '다 쓴 다음 광고 판별기로 기계의 판단 보기', '기계 판단을 활동지에 옮겨 적기'], 15, ('../adcheck.html', '광고 판별기')),
    tbl('함께 확인', ['문구', '판단', '근거'], [['가입만 해도 3만 포인트, 첫 충전은 두 배', '유인', '포인트, 충전'], ['오늘 경기 결과 맞히고 용돈 벌자. 환전 3분', '유인', '맞히고 벌자, 환전'],
        ['체육대회 응원 행사, 참가한 반 모두 간식', '<em>아님</em>', '건 것이 없고 우연이 아님'], ['독서 퀴즈 추첨, 참가비 없음, 상품은 책', '<em>아님</em>', '추첨이지만 건 것이 없음']], rv='row'),
    two('기계는 이렇게 틀립니다', ('잘못 가린다', '«추첨», «이벤트»라는 낱말만 보고 멀쩡한 학교 행사를 도박 유인으로 잡습니다.'), ('놓친다', '«충전», «환전» 같은 낱말을 뺀 새 광고는 그냥 지나칩니다.')),
    act('활동 2 · S', '판별 규칙 만들기', ['내 근거를 «만약 ~이면 ~이다»로 쓰기', '판별기의 규칙을 고쳐 정답 수 올려 보기', '새 문구 셋으로 다시 시험하기'], 15, ('../adcheck.html', '광고 판별기')),
    say('규칙의 예', [('만약 «충전»이나 «환전»이 있으면 → 도박 유인을 의심한다', ''), ('만약 결과를 맞히면 돈을 준다고 하면 → 도박이다', ''), ('만약 마감과 선착순을 함께 내세우면 → 따져 볼 시간을 빼앗는 것이다', '')]),
    act('활동 3 · S', '옆 모둠 규칙 시험하기', ['규칙을 옆 모둠과 바꾸기', '글자 그대로만 적용해 문구 여섯 장 가리기', '맞게 잡음, 놓침, 잘못 잡음을 세기', '규칙 한 줄 고치기'], 5),
    q('기계의 판별 결과를<br>그대로 믿으면 안 되는 까닭은?', '놓치는 경우와 잘못 잡는 경우로 나누어 활동지 2번에 씁니다.', k='정리'),
    pt('정리', ['기계는 <b>낱말</b>을 보고, 사람은 <b>돈을 거는지와 누가 이득을 보는지</b>를 봅니다.', '낱말을 바꾼 새 광고는 놓치고, 멀쩡한 행사는 잘못 가릴 수 있습니다.', '<b>마지막 판단과 책임은 사람</b>에게 있습니다.']),
    q('나의 디지털 선언문<br>«나는 ______ 하겠다.»', '활동지 3번에 한 문장으로 씁니다. 학급 게시판에 모읍니다.', k='정리'),
    look(['도박 유인 광고의 낱말과 장치를 짚을 수 있다. (S)', '기계의 판단을 내 판단과 견주어 따지고, 근거를 조건으로 나타낼 수 있다.']),
    helps(),
])

# ------------------------------------------------------------ 수학
deck('math', '수학 심화', '모의실험으로 베팅 손실 확인하기', 'math', [
    cover('교과 심화 · 수학 1차시', '모의실험으로<br>베팅 손실 확인하기', '오래 할수록 잃는다를 수로 말하기', 'T'),
    box('오늘의 게임', '수업용 게임 규칙', '한 판에 1,000원을 걸고 주사위를 한 번 던진다. 6이 나오면 건 돈을 포함해 5,000원을 받고, 다른 눈이 나오면 건 돈을 잃는다.', '<p class="sub">1,000원이 5,000원이 됩니다. 할 만한 게임일까요?</p>', k='생각 열기'),
    vote('1,000원을 걸어 5,000원을 받는 게임', '할 만하다', '손해다', '', ''),
    pt('오늘 할 일', ['<b>식으로</b> 600판의 평균 손익 구하기', '<b>실험으로</b> 60판, 600판, 6,000판 견주기', '<b>따져 보기</b> «지면 두 배로 걸기»가 통하는지']),
    act('활동 1 · T', '손익 구하기', ['6이 나올 확률 쓰기', '600판 가운데 6이 나오는 횟수(평균) 구하기', '건 돈 합계, 받는 돈 합계, 손익 구하기'], 15),
    tbl('600판을 하면', ['구할 것', '식', '값'], [['6이 나올 확률', '', '1/6'], ['6이 나오는 횟수', '600 × 1/6', '100번'], ['건 돈 합계', '1,000 × 600', '600,000원'], ['받는 돈 합계', '5,000 × 100', '500,000원'], ['손익', '500,000 − 600,000', '<em>−100,000원</em>']], rv='row'),
    q('60판만 하면<br>딸 수도 있을까요?', '예상을 활동지에 쓰고 실험합니다.', k='T 따져 보기'),
    act('활동 2 · T', '모의실험과 견주기', ['판 수마다 손익 예상 쓰기', '주사위 손익 실험으로 확인하고 옮겨 적기', '한 판당 손익 계산하기'], 15, ('../dice.html', '주사위 손익 실험')),
    num('−167', '원', '한 판당 평균 손익입니다. 5,000 × 1/6 − 1,000. 판 수가 적으면 딸 때도 있지만, 늘수록 이 값에 가까워집니다.', k='한 판당', ask='한 판에 평균 얼마를 따거나 잃을까요?'),
    two('적게 하면, 많이 하면', ('60판', '운에 따라 따기도 하고 잃기도 합니다. 그래서 «할 만하다»고 느낍니다.'), ('6,000판', '상대도수가 확률에 가까워집니다. 손익은 약 −1,000,000원 둘레에 모입니다.')),
    q('지면 두 배로 걸면<br>언젠가는 따지 않을까요?', '', k='활동 3'),
    tbl('질 때마다 두 배', ['연속으로 진 횟수', '1번', '2번', '3번', '5번', '10번'], [['이번 판에 건 돈', '1,000', '2,000', '4,000', '16,000', '<em>512,000</em>'], ['그때까지 건 돈', '1,000', '3,000', '7,000', '31,000', '<em>1,023,000</em>']],
        foot='열한 번째에 이기면 남는 돈은 1,000원입니다.', rv='col'),
    bars('그때까지 건 돈', [('1번 짐', 1000, '1,000원', False), ('3번 짐', 7000, '7,000원', False), ('5번 짐', 31000, '31,000원', False), ('8번 짐', 255000, '255,000원', False), ('10번 짐', 1023000, '1,023,000원', True)], k='질 때마다 두 배', foot='처음 몇 번은 막대가 보이지도 않습니다. 그래서 괜찮아 보입니다.'),
    num('1,000', '원', '을 벌려고 200만 원이 넘는 돈을 겁니다. 돈이 떨어지거나 한도에 걸리면 그때까지 건 돈을 모두 잃습니다.'),
    tbl('한 달이면', ['하루', '한 달', '평균 손실'], [['30판', '900판', '<em>약 150,000원</em>']], k='활동 4', foot='900 × 167원. 받는 돈 750,000원 − 건 돈 900,000원.'),
    vote('다시 묻습니다.<br>1,000원을 걸어 5,000원을 받는 게임', '할 만하다', '손해다', 'B', '한 판마다 평균 167원씩 잃습니다. 처음 손든 수와 견주어 봅니다.', k='다시 대결'),
    q('내가 수학적으로<br>도박을 하지 않는 까닭', '활동지 4번에 한 문장으로 씁니다. 숫자를 하나 넣어 봅니다.', k='정리'),
    look(['확률로 평균 손익을 구할 수 있다. (T)', '모의실험 결과가 계산값에 가까워짐을 설명할 수 있다. (T)', '«두 배로 걸기»가 통하지 않는 까닭을 수로 말할 수 있다. (T)']),
    helps(),
])

# ------------------------------------------------------------ 음악 1
deck('music1', '음악 심화 1', '거절 문장을 가사로', 'music1', [
    cover('교과 심화 · 음악 1/2차시', '거절 문장을<br>가사로', '따라 부르기 쉬운 후렴 만들기', 'OP'),
    act('생각 열기', '귀에 남은 말 찾기', ['캠페인송을 1절만 듣기', '듣는 동안 귀에 남은 말 적기', '왜 그 말이 남았는지 짝과 이야기하기'], 3),
    q('자꾸 입에 맴도는 노래에는<br>어떤 공통점이 있을까요?', '떠오르는 대로 말해 봅니다.'),
    pt('따라 부르기 쉬운 후렴', ['<b>짧다</b> 한 줄이 한 호흡', '<b>되풀이한다</b> 같은 줄이 두 번 이상', '<b>줄 길이가 비슷하다</b> 글자 수가 고르다', '<b>할 말이 하나다</b>']),
    pt('오늘 할 일', ['<b>O 멈추기</b> 거절 문장 모으기', '네 줄 후렴 만들기', '<b>P 함께하기</b> 1절 쓰기']),
    act('활동 1 · O', '거절 문장 모으기', ['상황 셋에 내가 실제로 할 수 있는 말 쓰기', '모둠에서 가장 힘 있는 문장 고르기'], 10),
    act('활동 2 · O', '후렴 만들기', ['고른 문장을 네 줄로 다듬기', '줄마다 글자 수 세어 비슷하게 맞추기', '소리 내어 읽어 보기'], 15, ('../lyrics.html', '가사 다듬기')),
    tbl('후렴의 예', ['줄', '가사', '글자 수'], [['1', '나는 안 해 딱 잘라 말해', '9'], ['2', '한 판이 열 판 되니까', '8'], ['3', '나는 안 해 같이 멈추자', '9'], ['4', '우리는 서로의 편이니까', '10']], foot='1줄과 3줄을 같은 말로 시작하면 외우기 쉽습니다.'),
    two('가사를 고를 때', ('겁주는 말보다', '«인생 망한다» 같은 말은 남의 이야기처럼 들립니다.'), ('내가 할 행동을', '«나는 안 해», «같이 멈추자»처럼 부르는 사람이 주인공인 말을 고릅니다.')),
    act('활동 3 · P', '1절 쓰기', ['권유받는 장면', '흔들리는 마음', '멈추는 결심', '함께하자는 말'], 10, ('../lyrics.html', '가사 다듬기')),
    pt('손뼉에 맞추어 읽기', ['모둠마다 후렴을 손뼉에 맞추어 읽습니다.', '듣는 모둠은 <b>귀에 남은 한 줄</b>을 말해 줍니다.', '가장 많이 나온 줄이 그 모둠의 <b>핵심 줄</b>입니다.'], k='정리'),
    pt('다음 시간', ['모둠 가사 한 편을 정해 옵니다.', '다음 시간에 이 가사로 곡을 만듭니다.']),
    look(['거절 문장을 내 말로 쓸 수 있다. (O)', '후렴을 부르기 쉽게 다듬고, 가사에 함께하자는 말을 담았다. (P)']),
])

# ------------------------------------------------------------ 음악 2
deck('music2', '음악 심화 2', 'AI 캠페인송 만들고 나누기', 'music2', [
    cover('교과 심화 · 음악 2/2차시', 'AI 캠페인송<br>만들고 나누기', '우리 가사에 어울리는 음악 찾기', 'OP', 'pe-together.jpg'),
    q('같은 가사라도<br>음악이 달라지면<br>무엇이 달라질까요?', '후렴을 느리고 조용하게 한 번, 빠르고 힘차게 한 번 읽어 봅니다.'),
    pt('오늘 할 일', ['요청문 짜기', '듣고 고치기 두 번', '<b>P 함께하기</b> 다른 모둠 곡 듣고 쓸 곳 정하기']),
    pt('지킬 것', ['AI 음악 도구는 <b>선생님 계정</b>으로 시연합니다.', '요청문에 <b>가수 이름이나 노래 제목</b>을 넣지 않습니다.', '목소리와 개인 정보를 올리지 않습니다.', 'AI로 만들었다는 사실을 곡과 함께 밝힙니다.']),
    act('활동 1', '요청문 짜기', ['갈래 정하기', '빠르기, 분위기, 악기 정하기', '꼭 들어갈 후렴 가사 쓰기'], 10, ('../lyrics.html', '가사 다듬기')),
    tbl('요청문에 넣을 것', ['정할 것', '예'], [['갈래', '밴드, 힙합, 동요풍, 응원가'], ['빠르기와 분위기', '보통 빠르기, 밝고 단단하게'], ['악기', '통기타와 손뼉'], ['후렴', '두 번 되풀이']]),
    act('활동 2', '듣고 고치기', ['만들어진 곡 듣기', '좋았던 점과 고칠 점을 음악 요소로 쓰기', '요청문을 고쳐 한 번 더 만들기'], 15),
    two('고칠 점은 음악 요소로', ('이렇게 쓰지 않고', '«마음에 안 든다», «별로다»'), ('이렇게 씁니다', '«후렴이 너무 빨라 가사가 안 들린다 → 빠르기를 늦추고 후렴을 두 번 되풀이»')),
    act('활동 3 · P', '다른 모둠 곡 듣기', ['거절 문장이 또렷이 들리는지 ○ △', '따라 부르기 쉬운지 ○ △', '한마디 쓰기'], 10),
    q('우리 곡을 학교에서<br>언제, 어디에서, 어떻게<br>들려줄까요?', '활동지 1번에 씁니다.', k='P 함께하기'),
    pt('쓸 곳의 예', ['STOP 수업 주간 점심 방송', '급식실 앞 게시판에 후렴 가사 붙이기', '축제 무대에서 직접 부르기']),
    q('음악으로 전하는<br>나의 메시지', '활동지 2번에 한 문장으로 씁니다.', k='정리'),
    look(['가사에 어울리는 음악 요소를 골라 요청할 수 있다.', '결과를 듣고 요청을 고쳤고, 우리 곡으로 함께할 방법을 정했다. (P)']),
    helps(),
])

for fn, lab, title, ws, slides in D:
    body = '\n'.join(slides).replace('{LAB}', lab)
    t = '%s — 광평중학교 STOP 도박예방교육 수업 슬라이드' % title
    out = ('<!DOCTYPE html>\n<html lang="ko">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
           '<title>%s</title>\n<meta property="og:title" content="%s">\n<meta property="og:description" content="%s · 방향키나 화면을 눌러 넘깁니다">\n%s\n<style>%s</style>\n</head>\n<body>\n'
           '<div id="fit"><div id="stage">\n%s\n</div></div>\n'
           '<div id="bar"><span class="t">%s · %s</span><button id="bp">이전</button><span id="cnt"></span><button id="bn">다음</button>'
           '<button id="bf">전체 화면</button><button id="bpr" class="x">PDF 저장</button>'
           '<a href="../ws/%s.html" target="_blank" rel="noopener">활동지</a><a class="x" href="../archive.html#sWs">자료 모음</a></div>\n'
           '<script>%s</script>\n</body>\n</html>\n'
           % (t, t, lab, FONT, CSS, body, lab, html.escape(title), ws, JS))
    io.open(os.path.join(HERE, fn + '.html'), 'w', encoding='utf-8', newline='\n').write(out)
print(len(D), 'decks', sum(len(d[4]) for d in D), 'slides')
