# -*- coding: utf-8 -*-
"""2026-12-30: カンペの発音表示の見くらべ(lab/kanpe-ui/)。本編には入れない試作ページの点検。
  1 作り: index.html は make.py の出力と同じ・綴りは元のまま・大小は決めた形・画面に出さない言葉が無い・本編のページからつながっていない・外への通信が無い
  2 A は本編と同じ: 本編の実物の画面(doh_dep_checkin)に同じ文を出して、語の位置・大きさ・色を比べる(言う前と、判定のあと)
  3 同じ条件: A〜D で、語の位置と大きさが同じ(言う前と言い終わり)。はみ出し・重なりが無い(幅360〜430・高さ640〜915)
  3E 案E(動き): 言う前はどの語もふつうの幅・グレー。1/60秒ごとに最後まで見て、どの語も左の端と行が動かない・強い語は広がるだけ、弱い語は縮むだけ・となりの語や枠に当たらない・
     その語の音の間だけ動く・黒くなる進みと幅の進みが同じ・伸びの半分以上が母音の間に起きる・のばす声では1語の伸びに0.15秒以上かかる(目で追える)・光らない
     のばす声は、ふつうの声と比べて、強い母音の所だけが長い
  4 進み方: 声どおり=語の時刻に合わせて黒くなる(強い語は長く、弱い語は短く)/C の点は拍の瞬間に一番明るい/今の本編=言い終わるまで変わらず、いっぺんに黒くなる
  5 宣言: 全部同じ大きさ。下線あり・なしで、変わるのは下線だけ
     少しのばす声は強い母音が1.4倍。弱い語の長さは3つの声で同じ
  6 声: 声の出だしが時刻表と合う・ゆっくりは同じ声を時間だけのばした長さ・最後まで流れて止まる
使い方: python3 -B tour-src/tests/test_kanpeui1230.py   写真: KUI_SHOTS=<フォルダ>   手元のブラウザ: KUI_CHROME=<chromium>"""
import json, os, re, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); LAB = os.path.join(ROOT, 'lab', 'kanpe-ui')
sys.path.insert(0, os.path.join(LAB, 'tools'))
import capture, make
from capture import serve, sync_playwright, CUE
SHOTS = os.environ.get('KUI_SHOTS'); EXE = os.environ.get('KUI_CHROME'); bad = []; n_ok = 0
def chk(name, ok, info=''):
    global n_ok
    print(('OK  ' if ok else 'NG  ') + name + ('' if ok else '  → ' + str(info)[:600]), flush=True)
    if ok: n_ok += 1
    else: bad.append(name)
TEXT = {'s1': '*Dad* was going to *ask* you to *help*.', 's2': 'Can *I* *have* a *window* *seat*?', 's3': '*Please* *issue* the *ticket*.', 's4': 'We will *call* a *car* with an *app* on my *phone*.'}
OATH = 'We will travel around the world together, and have fun every day.'
page = open(os.path.join(LAB, 'index.html'), encoding='utf-8').read()
chk('1 index.html は make.py の出力と同じ', page == make.build())
RECT = "()=>[].map.call(document.querySelectorAll('#panel>.cue .w'),function(w){var a=w.getBoundingClientRect(),c=getComputedStyle(w);return [w.firstChild.textContent,+a.left.toFixed(1),+a.top.toFixed(1),+a.width.toFixed(1),+a.height.toFixed(1),parseFloat(c.fontSize),c.color,c.textDecorationLine]})"
GRAY = 'rgb(107, 101, 82)'; INK = 'rgb(16, 19, 31)'
def near(a, b, tol=.6): return len(a) == len(b) and all(x[0] == y[0] and all(abs(p - q) <= tol for p, q in zip(x[1:6], y[1:6])) for x, y in zip(a, b))
def lum(c): r = [int(v) for v in re.findall(r'\d+', c)[:3]]; return sum(r)
with sync_playwright() as pw:
    srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]; br = capture.launch(pw, EXE); errs = []; ext = []
    def demo(w=390, h=858, dsf=1):
        ctx = br.new_context(viewport={'width': w, 'height': h}, device_scale_factor=dsf); p = ctx.new_page()
        p.on('pageerror', lambda e: errs.append(str(e)[:200])); p.on('request', lambda r: ext.append(r.url) if not r.url.startswith((base, 'data:', 'blob:')) else None)
        p.goto(base + '/lab/kanpe-ui/index.html'); p.wait_for_timeout(250); return ctx, p
    def at(p, t=None, **o):
        o.setdefault('voice', True); p.evaluate("(a)=>{KUI.set(a[0]);KUI.render(a[1])}", [o, -1 if t is None else t])
    ctx, p = demo(dsf=2 if SHOTS else 1)
    D = p.evaluate("()=>KUI.data.lines")
    for k, m in TEXT.items():
        at(p, s=k, pat='A'); got = p.evaluate("()=>[].map.call(document.querySelectorAll('#panel>.cue .w'),function(w){return w.classList.contains('s')?w.textContent.replace(/^(.*?)([.,?!]*)$/,'*$1*$2'):w.textContent}).join(' ')")
        chk('1 文 %s の綴りと大小: %s' % (k, m), got == m, got)
    vis = p.evaluate("()=>document.body.innerText") ; allt = vis
    for k in ('s1', 's2', 's3', 's4', 'oath'): at(p, s=k); allt += p.evaluate("()=>document.body.innerText")
    chk('1 画面に「復習・テスト・測定・レッスン・gonna」が無い', not re.search('復習|テスト|測定|レッスン|gonna', allt), re.findall('復習|テスト|測定|レッスン|gonna', allt))
    linked = [f for f in ('index.html', 'tour/index.html', 'world/index.html', 'dubai/index.html', 'guam/index.html', 'tour/doha/index.html', 'sw.js') if 'kanpe-ui' in open(os.path.join(ROOT, f), encoding='utf-8').read()]
    chk('1 本編のページから、この試作へつながっていない', not linked, linked)
    # ---- 2 本編の実物と比べる(下の切り替えの帯 78px ぶんだけ、試作の窓を高くしてある) ----
    rc, rp = capture.open_scene(br, base, 'tour/doha/', 'doh_dep_checkin', 780)
    for k, m in TEXT.items():
        rp.evaluate(CUE, [0, m, 'Good afternoon.']); rp.wait_for_timeout(900); a = rp.evaluate(RECT)
        at(p, s=k, pat='A', voice=False); b = p.evaluate(RECT)
        chk('2 %s 言う前: 本編と、位置・大きさ(0.6px以内)・色が同じ' % k, near(a, b) and [x[6] for x in a] == [x[6] for x in b], (a, b))
        rp.evaluate("(t)=>{var r=[{transcript:t,confidence:.9}];r.isFinal=true;window.__sr.onresult({resultIndex:0,results:[r]})}", m.replace('*', ''))
        rp.evaluate("()=>new Promise(function(ok){var n=0;(function f(){var c=document.querySelector('#panel>.cue');if((c&&c.classList.contains('ev'))||n++>60)return ok();requestAnimationFrame(f)})()})")
        ev = rp.evaluate("()=>{var c=document.querySelector('#panel>.cue');if(!c||!c.classList.contains('ev'))return null;[].forEach.call(c.querySelectorAll('.w'),function(w){w.style.transition='none'});return (%s)()}" % RECT)
        p.evaluate("()=>KUI.render(KUI.data.lines[KUI.S.s].end+.31)"); p.wait_for_timeout(200); c = p.evaluate(RECT)
        chk('2 %s 言い終わり: 本編と同じ色・大きさで、いっぺんに黒' % k, bool(ev) and near(ev, c) and {x[6] for x in ev} == {x[6] for x in c} == {INK}, (ev, c))
    for w, h in ((360, 640), (390, 700), (412, 760)):      # 低い画面では、試作は絵の上を切って帯の場所を作る。窓の大きさが同じなら、カンペの箱と字の大きさも本編と同じ
        rp.set_viewport_size({'width': w, 'height': h}); rp.wait_for_timeout(400); c2, q = demo(w, h); o = []
        for k, m in TEXT.items():
            rp.evaluate(CUE, [0, m, 'Good afternoon.']); rp.wait_for_timeout(500); at(q, s=k, pat='A', voice=False); H = "()=>document.querySelector('#panel>.cue').clientHeight"
            a, b = rp.evaluate(RECT), q.evaluate(RECT); hh = (rp.evaluate(H), q.evaluate(H))
            if [x[5] for x in a] != [x[5] for x in b] or abs(hh[0] - hh[1]) > 1: o.append((k, hh, a[0][5], b[0][5]))
        chk('2 %dx%d カンペの箱の高さと字の大きさが、同じ窓の本編と同じ' % (w, h), not o, o); c2.close()
    rc.close()
    # ---- 3 同じ条件・はみ出し ----
    for k in TEXT:
        rs = []
        for pat in 'ABCD':
            at(p, s=k, pat=pat); a = p.evaluate(RECT); at(p, 9, s=k, pat=pat); rs += [a, p.evaluate(RECT)]
        chk('3 %s A〜D で、語の位置と大きさが同じ(言う前・言い終わり)' % k, all(near(rs[0], r, .1) for r in rs[1:]))
    # ---- 3E 案E の動き。1/60秒ごとの位置・幅・色 ----
    FILM = """(o)=>{KUI.set({pat:'E',s:o[0],lv:o[1]||2,voice:true});if(!o[1])KUI.step({lv:0});var L=KUI.line(),T=[-1],t;for(t=0;t<L.end+.3;t+=1/60)T.push(t);
      return {line:L,f:KUI.els().map(x=>x.f),T:T,F:T.map(function(t){KUI.render(t);return KUI.els().map(function(x,i){var a=x.e.getBoundingClientRect(),y=x.e.style,g=(y.backgroundImage.match(/([-\\d.]+)px/g)||[]).map(parseFloat);
        return {l:a.left,t:a.top,r:a.right,w:a.width,b:a.bottom,h:x.r.w,fs:getComputedStyle(x.e).fontSize,c:getComputedStyle(x.e).color,bg:y.backgroundImage,g:g,p:KUI.prog(i,t),sh:y.boxShadow+y.textShadow+y.filter}})})}}"""
    def film(q, k, lv, right=360):
        r = q.evaluate(FILM, [k, lv]); W = r['line']['w']; F = r['F']; T = r['T']; ng = []; slow = []; share = []; push = 0
        for i, w in enumerate(W):
            R = [f[i] for f in F]; z = R[0]; f = r['f'][i]
            if any(abs(x['l'] - z['l']) > .11 or abs(x['t'] - z['t']) > .11 or abs(x['b'] - z['b']) > .11 or x['fs'] != z['fs'] for x in R): ng.append((w['t'], '左の端か行が動いた'))
            if abs(z['w'] - z['h']) > .05 or z['c'] != GRAY: ng.append((w['t'], '言う前がふつうの幅・グレーでない', z['w'], z['h'], z['c']))
            d = [y['w'] - x['w'] for x, y in zip(R, R[1:])]
            if (min(d) < -.02 if w['big'] else max(d) > .02): ng.append((w['t'], '戻る動きがある'))
            if abs(R[-1]['w'] / z['h'] - f) > .003 or R[-1]['c'] != INK or not (f > 1.01 if w['big'] else abs(f - .76) < .001): ng.append((w['t'], '終わりの幅か色', R[-1]['w'] / z['h'], f, R[-1]['c']))
            for t, x in zip(T, R):
                p_ = (x['w'] / x['h'] - 1) / (f - 1)
                if abs(p_ - x['p']) > .02: ng.append((w['t'], t, '幅の進みがちがう', p_, x['p']))
                if x['g']:      # 強い語: 黒の先頭の位置 = 同じ進み
                    hh = (x['g'][1] - x['g'][0]) / 2; c = (x['g'][0] + x['g'][1]) / 2
                    if abs((c + hh) / (x['h'] + 2 * hh) - x['p']) > .02: ng.append((w['t'], t, '黒の進みがちがう', c, x['p']))
                    if set(re.findall(r'rgb\([^)]*\)', x['bg'])) != {GRAY, INK}: ng.append((w['t'], '色', x['bg']))
                elif 0 < x['p'] < 1 and (w['big'] or abs((lum(GRAY) - lum(x['c'])) / (lum(GRAY) - lum(INK)) - x['p']) > .02): ng.append((w['t'], t, '色の進みがちがう', x['c'], x['p']))
                if x['sh']: ng.append((w['t'], '光'))
                if (t < w['a'] and x['p'] > 0) or (t > max(w['b'], w.get('vend', 0)) + .001 and x['p'] < 1): ng.append((w['t'], t, '語の音の外で動いた', x['p']))
            if w['big']:
                P = lambda t: q.evaluate("(a)=>KUI.prog(a[0],a[1])", [i, t]); share.append(P(w['vend']) - P(w['beat'])); ps = [(t, x['p']) for t, x in zip(T, R)]
                slow.append((next(t for t, v in ps if v > .95) - max(t for t, v in ps if v < .05), w['t']))
        for f in F:
            for m, n in zip(f, f[1:]):
                if n['l'] > m['l'] and n['l'] - m['r'] < 5: ng.append(('となりに近すぎる', m['r'], n['l']))
            if max(x['r'] for x in f) > right: ng.append(('枠の外', max(x['r'] for x in f)))
        return ng, slow, share, r['f']
    for k in TEXT:
        at(p, s=k, pat='A'); a = p.evaluate(RECT); at(p, s=k, pat='E'); e = p.evaluate(RECT)
        chk('3E %s 言う前は、どの語もふつうの幅(字の大きさあたりの幅が A と同じ)・同じ色。字の大きさ A %s / E %s' % (k, a[0][5], e[0][5]), all(abs(x[3] / x[5] * y[5] - y[3]) < (.2 if x[5] == y[5] else .2 + len(x[0])) and x[6:8] == y[6:8] for x, y in zip(a, e)) and .75 <= e[0][5] / a[0][5] <= 1.001, (a, e))   # 字の幅が広い書体では、伸びる場所の分だけ、本編の部品(fitCue)が字を小さくする。大きさがちがう時の差は、1字ごとに幅を整数へ丸める書体のぶん(前後の2回で、1字あたり最大1px)
        for lv, vn in ((2, 'のばす声'), (1, '少しのばす声'), (0, 'ヘルプの最後のふつうの声')):
            ng, slow, share, f = film(p, k, lv)
            chk('3E %s %s 1/60秒ごと: 左の端と行が動かない・伸びるか縮むだけ・色と幅が同じ進み・当たらない・光らない(強い語 %.2f倍・弱い語 0.76倍)' % (k, vn, max(f)), not ng, (len(ng), ng[:4]))
            chk('3E %s %s 伸びの半分以上が母音の間(最少 %d%%)・1語の伸びにかかる時間は最短 %d〜最長 %d ミリ秒' % (k, vn, min(share) * 100, min(slow)[0] * 1000, max(slow)[0] * 1000), min(share) >= .5 and (lv < 2 or min(slow)[0] >= .15), (share, slow))
    for k in TEXT:      # 会話の声(「ふつう」だけ): 文字は伸びない。A と同じ画面
        d = []
        for t in (None, .3, .8, 9): at(p, t, s=k, pat='A'); a = p.evaluate(RECT); at(p, t, s=k, pat='E', lv=0); d.append(p.evaluate(RECT) == a)
        chk('3E %s 会話の「ふつう」では、文字が伸びも潰れもせず、場所も色も A と同じ' % k, all(d), d)
    CK = p.evaluate("()=>KUI.data.chunk"); want = {'s1': ['was going to', 'you to'], 's2': ['Can I', 'have a'], 's3': ['issue the'], 's4': ['We will', 'with an', 'on my']}
    got = {k: [' '.join(w['t'] for w in c['real']['w']) for c in CK[k]] for k in TEXT}; runs = {}
    for k in TEXT:      # 小さい語が2つ以上続く所は、もれなく入っている
        r, cur = [], []
        for w in D[k]['w'] + [dict(big=1, t='')]:
            if w['big']: r += [' '.join(cur)] if len(cur) > 1 else []; cur = []
            else: cur.append(w['t'])
        runs[k] = r
    chk('7 弱い塊: %s' % got, got == want and all(set(runs[k]) <= set(got[k]) for k in TEXT) and all(any(not w['big'] for w in c['real']['w']) for k in TEXT for c in CK[k]), (got, runs))
    ms = {got[k][n]: (round(c['slow']['end'] * 1000), round(c['real']['end'] * 1000)) for k in TEXT for n, c in enumerate(CK[k])}
    chk('7 塊の長さ(ゆっくり, 本当の速さ ミリ秒) %s: ゆっくりは1.5〜2.5倍' % ms, all(1.5 <= a / b <= 2.5 for a, b in ms.values()), ms)
    chk('7 本当の速さの塊は、ふつうの声の文の、その所と同じ長さ', all(abs(c['real']['end'] - (D[k]['w'][c['i'] + c['n'] - 1]['b'] - D[k]['w'][c['i']]['a'])) < .003 for k in TEXT for c in CK[k]))
    CF = "(o)=>{KUI.set({pat:'E',s:o[0],lv:2,voice:true});var z=KUI.els().map(x=>x.e.getBoundingClientRect().left);KUI.step({c:o[1],slow:o[2]});var T=[-1],t,E=KUI.line().end;for(t=0;t<E+.1;t+=1/60)T.push(t);return {z:z,end:E,F:T.map(function(t){KUI.render(t);return KUI.els().map(function(x,i){var a=x.e.getBoundingClientRect(),c=getComputedStyle(x.e);return {l:a.left,w:a.width/x.r.w,c:c.color,bg:x.e.style.backgroundImage,o:+c.opacity,p:KUI.prog(i,t)}})})}}"
    ng = []
    for k in TEXT:
        for n, c in enumerate(CK[k]):
            for slow in (1, 0):
                r = p.evaluate(CF, [k, n, slow])
                for i, w in enumerate(D[k]['w']):
                    R = [f[i] for f in r['F']]; inn = c['i'] <= i < c['i'] + c['n']; tag = (k, n, slow, w['t'])
                    if any(abs(x['l'] - r['z'][i]) > .11 for x in R): ng.append(tag + ('左の端が動いた',))
                    if not inn and any(x['o'] != .25 or x['c'] != GRAY or x['bg'] or abs(x['w'] - 1) > .002 for x in R): ng.append(tag + ('塊の外が動いた',))
                    if inn and (any(x['o'] != 1 for x in R) or R[0]['c'] != GRAY or R[-1]['c'] != INK): ng.append(tag + ('塊が黒くならない', R[-1]))
                    if inn and slow and any(abs(x['w'] - 1) > .002 for x in R): ng.append(tag + ('ゆっくりの時に幅が変わった',))
                    if inn and not slow and not (R[-1]['w'] > 1.05 if w['big'] else abs(R[-1]['w'] - .76) < .003): ng.append(tag + ('本当の速さの時の幅', R[-1]['w']))
    chk('7 塊の段: 塊だけが黒くなり、ほかは薄いまま動かない。ゆっくりの時は幅が変わらず、本当の速さの時に小さい語が0.76倍へ潰れる', not ng, ng[:5])
    ng = []; n = 0      # 書体で語の幅が変わり、折り返しが変わっても同じ
    for sp in (2, 4, 6, 8):
        tag = p.add_style_tag(content='.cue .w{letter-spacing:%dpx}' % sp)
        for k in TEXT: g = film(p, k, 2)[0]; n += 1; ng += [(sp, k) + tuple(x) for x in g]
        tag.evaluate('e=>e.remove()')
    chk('3E 語の幅がちがう書体でも(%d 通り)、動かない・当たらない・はみ出さない' % n, not ng, ng[:4])
    LG, MD = p.evaluate("()=>[KUI.data.long,KUI.data.mid]"); at(p, s='s1', pat='E', lv=0); NM = p.evaluate("()=>{var o={};['s1','s2','s3','s4'].forEach(function(k){KUI.set({s:k});o[k]=KUI.line()});return o}")
    chk('3E ふつうの声: 4文とも A〜D と同じ時刻(同じ声)', all(NM[k] == D[k] for k in TEXT) and sorted(NM) == sorted(MD) == sorted(LG) == sorted(TEXT), sorted(NM))
    ln3 = [[w for w in J['s1']['w'] if w['t'] == 'going'][0] for J in (NM, MD, LG)]; ms = [round((w['b'] - w['a']) * 1000) for w in ln3]
    chk('3E 文1 の going(これからする意味)は小さい語で、3つの声とも潰れた長さ %s ミリ秒' % ms, all(not w['big'] for w in ln3) and max(ms) < 130, ln3)
    for k in TEXT:      # window は、のばす時に n まで含める(ふつうの声で 0.10秒)
        A, M, B = NM[k]['w'], MD[k]['w'], LG[k]['w']; ln = lambda x: x['vend'] - x['beat']; ba = [.1 if x['t'] == 'window' else ln(x) for x in A if x['big']]
        m = [round(ln(x) / y, 2) for x, y in zip([x for x in M if x['big']], ba)]; v = [round(ln(x) - y, 3) for x, y in zip([x for x in B if x['big']], ba)]
        weak = all(abs((x['b'] - x['a']) - (y['b'] - y['a'])) < .004 for Y in (M, B) for x, y in zip(A, Y) if not x['big'])
        chk('3E %s 弱い語の長さは3つの声で同じ。強い母音は、少し=約1.4倍 %s・のばす=+0.05〜0.151秒 %s' % (k, m, v), weak and all(1.37 <= x <= 1.43 for x in m) and all(.05 <= x <= .151 for x in v), (A, M, B))
    OVER = """()=>{var c=document.querySelector('#panel>.cue').getBoundingClientRect(),W=[].slice.call(document.querySelectorAll('#panel>.cue .w')),o=[];
      function tr(w){var r=document.createRange();r.selectNodeContents(w.firstChild);var a=r.getBoundingClientRect(),f=parseFloat(getComputedStyle(w).fontSize),m=(a.top+a.bottom)/2;return {l:a.left,r:a.right,t:m-f*.42,b:m+f*.40,x:w.firstChild.textContent}}
      var R=W.map(tr);R.forEach(function(a,i){if(a.l<c.left+3||a.r>c.right-3||a.t<c.top||a.b>c.bottom)o.push('枠の外 '+a.x);for(var j=i+1;j<R.length;j++){var b=R[j];if(a.l<b.r-1&&b.l<a.r-1&&a.t<b.b-1&&b.t<a.b-1)o.push('重なり '+a.x+'/'+b.x)}});
      [].forEach.call(document.querySelectorAll('.dot'),function(d){var q=d.getBoundingClientRect();if(q.bottom>c.bottom-2)o.push('点が枠の外');});
      var e=document.querySelector('#panel>.cue');if(e.classList.contains('ovf'))o.push('スクロール');if(document.documentElement.scrollWidth>innerWidth)o.push('横にはみ出し');
      var b=document.getElementById('bar').getBoundingClientRect();if(c.bottom>b.top)o.push('帯がカンペに重なる');[].forEach.call(document.querySelectorAll('#bar button'),function(x){if(x.scrollWidth>x.clientWidth+1)o.push('ボタンの字 '+x.textContent)});return o}"""
    for w, h in ((360, 640), (390, 700), (390, 844), (412, 760), (430, 915)):
        c2, q = demo(w, h); o = []
        for k in TEXT:
            for pat in 'ABCDE':
                ts = [None, 9] + ([x['beat'] + d for x in D[k]['w'] if x['big'] for d in (-.01, .0, .05, .12)] if pat == 'D' else [x['a'] + d for x in LG[k]['w'] for d in (.03, .15)] if pat == 'E' else [])
                for t in ts:
                    at(q, t, s=k, pat=pat); r = q.evaluate(OVER); o += ['%s%s %s: %s' % (k, pat, t, x) for x in r]
        for ul in (True, False): at(q, 1.0, s='oath', ul=ul); o += ['誓い: ' + x for x in q.evaluate(OVER)]
        chk('3 %dx%d はみ出し・重なりが無い(A〜E・4文・誓い。D と E は動いている間も)' % (w, h), not o, sorted(set(o))[:8]); c2.close()
    # ---- 4 進み方 ----
    for k in TEXT:
        L = D[k]; ng = []
        for i, x in enumerate(L['w']):
            for t, want in ((x['a'] - .005, 'gray'), ((x['a'] + x['b']) / 2, 'mid'), (x['b'] + .005, 'ink')):
                at(p, t, s=k, pat='A'); col = p.evaluate(RECT)[i][6]
                if not {'gray': col == GRAY, 'ink': col == INK, 'mid': lum(INK) < lum(col) < lum(GRAY)}[want]: ng.append((x['t'], want, col))
        chk('4 %s 声どおり: どの語も、その語の音の間だけでグレーから黒へ変わる' % k, not ng, ng)
        s = [x['b'] - x['a'] for x in L['w'] if x['big']]; v = [x['b'] - x['a'] for x in L['w'] if not x['big']]
        chk('4 %s 強い語の平均 %d ミリ秒 > 弱い語の平均 %d ミリ秒' % (k, sum(s) / len(s) * 1000, sum(v) / len(v) * 1000), sum(s) / len(s) > sum(v) / len(v))
        glow = "()=>[].map.call(document.querySelectorAll('.dot'),function(d){return parseFloat((d.style.boxShadow.match(/([\\d.]+)px/g)||['0'])[2]||0)})"
        ng = []
        for j, x in enumerate([x for x in L['w'] if x['big']]):
            g = []
            for d in (-.02, .001, .1, .5): at(p, x['beat'] + d, s=k, pat='C'); g.append(p.evaluate(glow)[j])
            if not (g[0] == 0 and g[1] > g[2] > g[3]): ng.append((x['t'], g))
        chk('4 %s C の点: 拍の前は光らず、拍の瞬間に一番明るく、静かに消える' % k, not ng and len(ng) == 0, ng)
        cols = []
        for t in (0, L['end'] / 2, L['end'], L['end'] + .29): at(p, t, s=k, pat='A', voice=False); cols.append({x[6] for x in p.evaluate(RECT)})
        chk('4 %s 今の本編: 言い終わって判定が出るまで、1語も変わらない' % k, all(c == {GRAY} for c in cols), cols)
        at(p, 9, s=k, pat='B'); r = p.evaluate(RECT); tint = {x[6] for x, y in zip(r, L['w']) if y['big']}; ink = {x[6] for x, y in zip(r, L['w']) if not y['big']}
        chk('4 %s B: 色が付くのは強い語だけ' % k, ink <= {INK} and len(tint) == 1 and tint != ink, (tint, ink))
    # ---- 5 宣言 ----
    at(p, 2.6, s='oath', ul=True); p.wait_for_timeout(400); a = p.evaluate(RECT); at(p, 2.6, s='oath', ul=False); p.wait_for_timeout(400); b = p.evaluate(RECT)
    chk('5 宣言の文は元のまま', ' '.join(x[0] for x in a) == OATH, a)
    chk('5 宣言は全部同じ大きさ(%s px)' % a[0][5], len({x[5] for x in a + b}) == 1 and a[0][5] > 28, {x[5] for x in a + b})
    chk('5 下線ありは、いまの語 fun だけに下線', [x[0] for x in a if x[7] == 'underline'] == ['fun'], a)
    chk('5 下線なしは下線が0。位置・大きさ・色は同じ', not [x for x in b if x[7] != 'none'] and near(a, b, .1) and [x[6] for x in a] == [x[6] for x in b], b)
    # ---- 6 声 ----
    r = p.evaluate("""async()=>{var o={};for(var k in KUI.data.voice){if(/-slow$/.test(k))continue;var b=await KUI.buf(k),s=/-c/.test(k)?b:await KUI.buf(k+'-slow'),d=b.getChannelData(0),m=0,i;for(i=0;i<d.length;i++)m=Math.max(m,Math.abs(d[i]));for(i=0;i<d.length&&Math.abs(d[i])<m*.03;i++);
        o[k]=[i/b.sampleRate,b.duration,s.duration]}return o}""")
    chk('6 声は A〜D と誓いの5本・のばす声4本・少しのばす声4本・塊8つの、ゆっくりと本当の速さ16本', sorted(r) == sorted(['oath'] + [k + t for k in TEXT for t in ('', '-long', '-mid')] + ['%s-c%d%s' % (k, n, t) for k in TEXT for n in range(len(CK[k])) for t in ('', 's')]), sorted(r))
    cd = {x: r.pop(x) for x in sorted(r) if '-c' in x}; ng = [(x, v) for x, v in cd.items() if v[0] > .06 or not -.02 < v[1] - CK[x[:2]][int(x[4])]['slow' if x[5:] else 'real']['end'] < .06]
    chk('6 塊の声16本: 頭の無音は0.06秒まで・長さが時刻表と合う', len(cd) == 16 and not ng, ng)
    for k, (on, du, sl) in r.items():
        a0 = ({'long': LG, 'mid': MD}[k[3:]][k[:2]] if '-' in k else D[k])['w'][0]['a']
        chk('6 %s 声の出だし %d ミリ秒と、時刻表の最初の語 %d ミリ秒の差が40ミリ秒以内・ゆっくりは 1/0.65 倍' % (k, on * 1000, a0 * 1000), abs(on - a0) <= .04 and abs(sl * .65 - du) < .06, (on, du, sl))
    def watch(p):      # 段ごとの時刻の記録 [[段, [t…]]…] と、終わりの状態
        seen = []
        for _ in range(400):
            st = p.evaluate("()=>[KUI.S.play,KUI.S.err||'',KUI.S.step,KUI.S.t]")
            if not seen or seen[-1][0] != st[2]: seen.append([st[2], []])
            seen[-1][1].append(st[3])
            if not st[0]: break
            p.wait_for_timeout(40)
        return st[:2], seen
    def flow_ok(seen, k):
        q = [{'c': n, 'slow': s} for n in range(len(CK[k])) for s in (1, 0)] + [{'lv': 2}, {'lv': 0}]
        en = [CK[k][n]['slow' if s else 'real']['end'] for n in range(len(CK[k])) for s in (1, 0)] + [LG[k]['end'], NM[k]['end']]
        return [x[0] for x in seen] == q and all(x[1] == sorted(x[1]) and x[1][-1] >= e for x, e in zip(seen, en))
    for pat, k in (('A', 's1'), ('C', 's2'), ('D', 's4'), ('E', 's1'), ('A', 'oath')):
        p.evaluate("(a)=>{KUI.set({pat:a[0],s:a[1],lv:2,voice:true,slow:false});document.querySelector('#bar button[aria-label=\"もういちど\"]').click()}", [pat, k])
        st, seen = watch(p)
        if pat == 'E': chk('6 E %s ▶で、弱い塊(ゆっくり→本当の速さ)→のばした文→ふつうの文の順に、それぞれ最後まで1回流れて止まる' % k, st == [False, ''] and flow_ok(seen, k), (st, seen))
        else: chk('6 %s %s ▶で声が流れ、最後まで進んで止まる' % (pat, k), st == [False, ''] and len(seen) == 1 and seen[0][0] is None and seen[0][1] == sorted(seen[0][1]) and seen[0][1][-1] >= D[k]['end'], (st, seen))
    p.evaluate("()=>KUI.set({pat:'E',s:'s4',lv:0,voice:true,slow:false})"); p.click('#panel .btn.help'); rooms = p.evaluate("()=>KUI.els().filter(x=>x.k.big).map(x=>parseFloat(x.e.style.marginRight)>0)"); st, seen = watch(p)
    chk('6 E 「ふつう」からヘルプを押した時も、伸びる場所が先に空く', len(rooms) == sum(1 for w in D['s4']['w'] if w['big']) == 4 and all(rooms), rooms)
    chk('6 E カンペの下の「ヘルプ」を押しても、同じ順に流れる(文4は塊が3つ)', st == [False, ''] and flow_ok(seen, 's4'), (st, seen))
    p.evaluate("()=>KUI.set({pat:'E',s:'s1',lv:2,voice:true,slow:false})"); p.click('#panel .cue .w:has-text("going")'); st, seen = watch(p)
    chk('6 E 塊の語を押すと、その塊だけが、ゆっくり→本当の速さで流れて、元の画面に戻る', st == [False, ''] and [x[0] for x in seen if x[0]] == [{'c': 0, 'slow': 1}, {'c': 0, 'slow': 0}] and p.evaluate("()=>KUI.S.step===null&&KUI.S.t===-1&&!document.querySelector('.cue .w.off')"), (st, seen))
    p.click('#panel .cue .w:has-text("Dad")'); p.wait_for_timeout(200); chk('6 E 塊でない語を押しても、何も流れない', not p.evaluate("()=>KUI.S.play"))
    p.evaluate("()=>KUI.set({pat:'E',s:'s4',lv:2,voice:true,slow:false})"); hear = []
    for lab, J, two in (('ふつうの声', NM, None), ('ヘルプ：弱い所だけ、のばした文、ふつうの文', NM, {'lv': 0}), ('少しのばす声', MD, None)):
        p.click('#bar button[aria-label="%s"]' % lab)
        for _ in range(180):
            p.wait_for_timeout(100); st = p.evaluate("()=>[KUI.S.play,KUI.S.t,KUI.S.s,KUI.S.err||'',[].filter.call(document.querySelectorAll('#bar.e3 [class^=v]'),x=>x.getAttribute('aria-pressed')==='true').map(x=>x.getAttribute('aria-label')).join(),KUI.S.step]")
            if not st[0]: break
        hear.append((lab, st[2] == 's4' and not st[3] and st[4] == lab and st[5] == two and J['s4']['end'] <= st[1] <= J['s4']['end'] + .75, st))
    chk('6 聞き比べ: E で声のボタンを押すと、同じ文がすぐその声で最後まで流れる', all(x[1] for x in hear), hear)
    p.click('#bar button[aria-label="ヘルプ：弱い所だけ、のばした文、ふつうの文"]')      # 続きのふつうの声: 伸びる動きも、ふつうの声の時刻に合う。途中でほかの文を押したら、そこで止まる
    for _ in range(300):
        p.wait_for_timeout(50)
        if p.evaluate("()=>!!KUI.S.step&&KUI.S.step.lv===0&&KUI.S.t>.3"): break
    w = p.evaluate("()=>[JSON.stringify(KUI.line())===JSON.stringify(KUI.data.lines.s4),KUI.els().every(function(x,i){return x.k===KUI.data.lines.s4.w[i]})]")
    p.click('#bar button[aria-label="文2"]'); p.wait_for_timeout(500); st = p.evaluate("()=>[KUI.S.s,KUI.S.step,KUI.S.play]")
    chk('6 続きのふつうの声では、動きもふつうの声の時刻。途中でほかの文を押すと、その文が弱い塊から始まる', w == [True, True] and st[0] == 's2' and st[1] and st[1].get('c') == 0 and st[2], (w, st))
    chk('1 外への通信が無い', not ext, ext[:3]); chk('1 ページのエラーが無い', not errs, errs[:3])
    if SHOTS:
        os.makedirs(SHOTS, exist_ok=True)
        for k, t in (('s1', .69), ('s2', .605), ('s3', .345), ('s4', 1.05)):
            for pat in 'ABCD': at(p, t, s=k, pat=pat); p.wait_for_timeout(60); p.screenshot(path=os.path.join(SHOTS, '%s-%s.png' % (k, pat)))
        for ul in (True, False): at(p, 2.6, s='oath', ul=ul); p.wait_for_timeout(500); p.screenshot(path=os.path.join(SHOTS, 'oath-%s.png' % ('on' if ul else 'off')))
    ctx.close(); br.close()
print('%d OK / %d NG' % (n_ok, len(bad)))
sys.exit(1 if bad else 0)
